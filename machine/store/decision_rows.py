"""Every row of `decisions` is written here, and says who it is by, where it came in, which version of the to-do it
answered and, for a snooze, until when (docs/intelligence.md, "Decisions bound and typed").

Record only. Nothing here decides whether a decision may be made, adds a check or a confirmation, or changes what
the owner, The Machine or anyone else may do: each path keeps its own rules, and this module only writes down what
that path knows, as it happens.

`decisions` keeps its six columns (id, suggestion_id, choice, feedback, source, created_at) and gains four:

- `actor`: who decided. OWNER; RULE or MODEL when The Machine did it by itself and the writer knows which (a fixed
  rule, or what a model wrote or judged); MACHINE when it was The Machine and the row does not say which; TEAMMATE (a
  teammate's answer, through their Machine); 'ai:<connection>' for a connected AI (AI: its Mark done, Snooze, Not needed or Rename, machine.app.ai_access.ai_decide); UNKNOWN.
- `surface`: where it came in, one of SURFACES. A tap on the dashboard page says which shell the page ran in when
  its User-Agent tells (the phone app, the desktop app), else 'dashboard'.
- `on_revision`: the version of the to-do that was on screen, as the client sent it with the tap (the to-do's `rev`
  in the status, machine/store/proposals.py). With `suggestion_id` it names one row of the proposal log, so the
  reference is columns, never text. NULL means not known: an older row, a tap from a client that sends none (Telegram,
  a notification button), a number that names no kept revision, or a to-do with a later version nobody dated (shown).
  It is never filled in from the newest version: that would say the owner saw what they may not have.
- `until`: the time a snooze ends, as decided then. `suggestions.snoozed_until` holds only the current one.

One writer: write(). Its `who` has no default, so a new writer cannot leave out who and where (a test checks that no
other code inserts into `decisions`). A writer that knows says so (BY_RULE, BY_MODEL, BY_MACHINE, or its own pair); a
path that takes its caller's `source` says AS_NAMED, and named() reads it from SOURCES and, per source, the id's prefix.
The same table types the rows from before these columns, once (ensure): `actor` only. Their `surface` stays NULL, as
'dashboard' then could be any shell, and their `on_revision` and `until` stay NULL: nobody noted them.

What the owner had on screen reaches write() without a parameter on every path: the web handler wraps the action in
tapped(), and a row by the owner for that same to-do takes the revision and the shell from it.

Nothing here holds message text. The rows leave with their to-do, as before (machine/work_removal.py, graph.delete_person)."""
from __future__ import annotations

import contextlib
import contextvars

from machine.store import proposals
from timeutil import now

OWNER, RULE, MODEL, MACHINE, TEAMMATE, UNKNOWN = 'owner', 'machine-rule', 'machine-model', 'machine', 'teammate', 'unknown'
AI = 'ai:'  # + the connection's id
AUTOMATIC = 'automatic'  # no surface: The Machine by itself
SURFACES = ('dashboard', 'phone_app', 'desktop_app', 'notification', 'telegram', 'talk', 'chat', 'fleet', 'connected_ai', 'siri', 'android', 'wear', 'slack', AUTOMATIC, 'unknown')

SAID_MAX = 20_000  # characters kept of one message; the owner's longer one is refused, never cut (machine/app/card_actions.py)

BY_RULE, BY_MODEL, BY_MACHINE = (RULE, AUTOMATIC), (MODEL, AUTOMATIC), (MACHINE, AUTOMATIC)
AS_NAMED = ('as', 'named')  # this path writes for whoever its caller's source names: named(source, id)

# decisions.source -> (actor, surface), when the id says nothing more
SOURCES = {
    'dashboard': (OWNER, 'dashboard'),
    'telegram': (OWNER, 'telegram'),
    'voice': (OWNER, 'talk'),
    'missed_work': (OWNER, 'dashboard'),  # Undo on a missed-work to-do
    'fleet': (TEAMMATE, 'fleet'),  # their answer, their Done, their decline
    'handled': (MODEL, AUTOMATIC),  # it looked done to a check
    'assistant': (MACHINE, AUTOMATIC),
    'agent': (MACHINE, AUTOMATIC),
    'auto': BY_RULE, 'auto_follow_up': BY_RULE, 'connected': BY_RULE, 'correction': BY_RULE, 'intercom_replies': BY_RULE,
    'moved': BY_RULE, 'signed_in': BY_RULE, 'slack_read': BY_RULE, 'used': BY_RULE,
}
# source -> ((id prefix, actor, surface), ...): what the id adds. Only under its own source: an id is the client's to
# choose, a source never is (App.decide_action), so no id can make a row the owner's or take it from them.
PREFIXES = {
    'dashboard': (('notify-', OWNER, 'notification'), ('chat-voice-', OWNER, 'talk'), ('chat-talk-', OWNER, 'talk'), ('chat-wear-', OWNER, 'wear'), ('talk-', OWNER, 'talk'),
                  ('siri-', OWNER, 'siri'),  # Siri on the iPhone app: Snooze, Mark done (machine/app/siri.py)
                  ('android-', OWNER, 'android'),  # the Android app's assistant (Gemini): the same two
                  ('wear-', OWNER, 'wear'),  # the Wear OS app: a to-do's buttons (machine/app/wear_todo.py); its chat is chat-wear-
                  ('slack-', OWNER, 'slack'),  # a message to the bot: its to-do's Do it and chat (machine/bot/run.py)
                  ('telegram-chat-', OWNER, 'telegram'),  # a message to the Telegram bot: the same (machine/app/telegram_chat.py)
                  ('main-chat-', OWNER, 'main_chat'),  # a message in Chat: the same (machine/app/main_chat.py)
                  ('chat-', OWNER, 'chat')),  # a word in the to-do's chat, after the longer chat- ids above
    'voice': (('siri-', OWNER, 'siri'), ('android-', OWNER, 'android'), ('wear-', OWNER, 'wear')),  # a send after Siri's or the Android assistant's confirmation (machine/app/siri.py)
    'fleet': (('fleet-handoff-wait-', RULE, 'fleet'), ('fleet-handoff-result-', RULE, 'fleet'), ('fleet-silent-undo-', RULE, 'fleet')),
    'assistant': (
        # a run read the owner's words as asking for it (send_now, do_now, "remind me on Tuesday")
        ('assistant:', MODEL, 'chat'), ('asked:', MODEL, 'chat'), ('snooze-ask:', MODEL, 'chat'),
        ('sent:', RULE, AUTOMATIC), ('after:', RULE, AUTOMATIC), ('ahead:', RULE, AUTOMATIC), ('code-draft:', RULE, AUTOMATIC),
        ('fault-stopped:', RULE, AUTOMATIC), ('reconnected:', RULE, AUTOMATIC), ('over:', RULE, AUTOMATIC),
        ('follow-up-', RULE, AUTOMATIC), ('followed-up:', RULE, AUTOMATIC), ('answered:', RULE, AUTOMATIC),
        ('outcome-wait:', RULE, AUTOMATIC), ('snooze-resumed:', RULE, AUTOMATIC), ('meet-close-', RULE, AUTOMATIC),
        ('new-doc:', RULE, AUTOMATIC), ('wrote-again:', RULE, AUTOMATIC), ('done-check:', RULE, AUTOMATIC),
    ),
}
COLUMNS = {'on_revision': 'ALTER TABLE decisions ADD COLUMN on_revision INTEGER', 'actor': 'ALTER TABLE decisions ADD COLUMN actor TEXT',
           'surface': 'ALTER TABLE decisions ADD COLUMN surface TEXT', 'until': 'ALTER TABLE decisions ADD COLUMN until TEXT'}

_INSERT = 'INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at,on_revision,actor,surface,until) VALUES(?,?,?,?,?,?,?,?,?,?)'
_INSERT_NEW = 'INSERT OR IGNORE INTO decisions(id,suggestion_id,choice,feedback,source,created_at,on_revision,actor,surface,until) VALUES(?,?,?,?,?,?,?,?,?,?)'

_TAP = contextvars.ContextVar('decision_tap', default=None)


def named(source, decision_id=''):
    """(actor, surface) of a row from its source and id: the table new rows without a writer's own word use, and the
    one the rows from before were typed by."""
    source, decision_id = str(source or ''), str(decision_id or '')
    for prefix, actor, surface in PREFIXES.get(source, ()):
        if decision_id.startswith(prefix):
            return actor, surface
    if source.startswith(AI) and len(source) > len(AI):
        return source, 'connected_ai'
    return SOURCES.get(source, (UNKNOWN, 'unknown'))


def shell(agent):
    """The surface of a tap on the dashboard page, from its User-Agent: the phone app's and the desktop app's own
    mark, else the page itself (a browser, or a shell that does not say)."""
    agent = str(agent or '')
    return 'phone_app' if ' TheMachineApp/' in agent else 'desktop_app' if agent.startswith('TheMachineDesktop/') else 'dashboard'


@contextlib.contextmanager
def tapped(args, agent=None, surface=None):
    """While an owner's action is carried out: the to-do it names, the revision the client had on screen (`rev`) and
    where it ran. Rows written for another to-do, or by anyone but the owner, take nothing from it."""
    args = args if isinstance(args, dict) else {}
    rev = args.get('rev')
    token = _TAP.set({'suggestion_id': args.get('suggestion_id'), 'surface': surface or shell(agent),
                      'rev': rev if isinstance(rev, int) and not isinstance(rev, bool) and rev > 0 else None})
    try:
        yield
    finally:
        _TAP.reset(token)


def shown(db, suggestion_id):
    """(revision, surface) the owner's tap on this to-do carries, each None when it carries none."""
    tap = _TAP.get()
    if not tap or not suggestion_id or tap['suggestion_id'] != suggestion_id:
        return None, None
    return (proposals.shown(db, suggestion_id, tap['rev']) if tap['rev'] else None), tap['surface']


def write(db, decision_id, suggestion_id, choice, feedback, source, at=None, *, who, until=None, on_revision=None, surface=None, ignore=False):
    """One decision. who: (actor, surface), or AS_NAMED. ignore: a row with this id stays as it is (INSERT OR IGNORE).
    Returns whether a row was written."""
    actor, where = named(source, decision_id) if who is AS_NAMED else who
    if actor == OWNER:
        seen, shell_ = shown(db, suggestion_id)
        on_revision = on_revision if on_revision is not None else seen
        if where == 'dashboard' and shell_:
            where = shell_
    return db.execute(_INSERT_NEW if ignore else _INSERT,
                      (decision_id, suggestion_id, choice, feedback, source, at or now(), on_revision, actor, surface or where, until)).rowcount > 0


def ensure(db):
    """The four columns, and once, as `actor` is added, who each row from before is by (named). Nothing else about an
    old row is filled in."""
    have = {r[1] for r in db.execute('PRAGMA table_info(decisions)')}
    for name, add in COLUMNS.items():
        if name not in have:
            db.execute(add)
    if 'actor' not in have:
        typed = {}
        for rowid, decision_id, source in db.execute('SELECT rowid,id,source FROM decisions').fetchall():
            typed.setdefault(named(source, decision_id)[0], []).append((rowid,))
        for actor, rows in typed.items():
            db.executemany('UPDATE decisions SET actor=? WHERE rowid=?', [(actor, r[0]) for r in rows])
