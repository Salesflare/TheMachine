"""Security levels: Standard (today's defaults) and Careful, one switch instead of many (docs/help/security-levels.md).

Two places pick a level:
- Settings, Security: the owner's own level, for this Machine, their Family rules and their Friends rules. It is a
  starting point: picking it sets the settings below; changing one afterwards shows Custom. Nothing is stored about
  the level itself, so it is always read from the settings as they are.
- A Work Fleet's owner or admin picks the Fleet's level on the account page. The control plane carries it in the
  directory ({'security': {'level': 'careful'}}). Careful there is a floor for this Machine's answers in that Fleet:
  no Always (every answer waits for the owner, or Never), Without names, only people from work accounts, no
  attachments in the Shared Graph, no card text in phone notifications for work cards, and no contact lookups.
  A member's own stricter choices stay; their looser stored choices are kept but count as the floor while it lasts.

The Network's two discovery switches (machine/fleet/discovery.py) follow the level too: on at Standard, off at Careful, unless the
owner set one themselves. Picking a level resets both to its default.

Neither level changes what needs the owner's OK to go out (every send, calendar write and final step waits for their
Send or confirm in both), nor Do it, its tools or coding agents. Standard changes nothing for anyone."""
from __future__ import annotations

import json
import sqlite3
from machine import grant_history
from machine.owner_error import OwnerError

LAYER = 0  # Standard and Careful, one switch for the owner's safety settings

LEVELS = ('standard', 'careful')
# The owner's own settings a level sets: key -> (Standard, Careful). Standard is exactly today's default.
OWN = {
    'notify_text': ('on', 'off'),       # card text in phone notifications
    'save_logins': ('on', 'off'),       # "Save for next time" offered when signing in to a site
    'learnings': ('on', 'off'),         # Offer to share learnings (machine/learning/team_learnings.py)
    'people_lookup': ('on', 'off'),     # Look up work contacts (machine/sources/enrichment.py)
    'help_topics': ('on', 'off'),       # Share what Help is asked (help_topics.py)
    'meet_asks': ('freebusy', 'off'),   # What other Machines may ask mine: free/busy for scheduling (machine/fleet/meet.py)
}
TEAM = ('learnings', 'help_topics')  # goes to The Machine team: Careful turns it off, and no level ever turns it on (machine/learning/help_improve.py)
FAMILY = {'availability': ('always', 'ask')}   # family.DEFAULT_RULES: free/busy times
FRIENDS = {'meeting': ('ask', 'never')}        # Friends: meeting context
ALL = '*'  # fleet.ALL: the rule for everyone in a group
SCHEMA = 'CREATE TABLE IF NOT EXISTS security_prefs(key TEXT PRIMARY KEY,value TEXT NOT NULL)'
OWN_PREFS = ('notify_text', 'save_logins', 'meet_asks')  # kept in security_prefs; the others where they always were
# No level shortens kept history: run detail stays the same at Careful as at Standard (machine/runs/experience.py). A keep_days row
# that Careful stored before is left in security_prefs and read by nothing.


READS = {
    'pref': 'SELECT value FROM security_prefs WHERE key=?',
    'offer': "SELECT value FROM team_learning_prefs WHERE key='offer'",
    'help_topics': "SELECT value FROM team_learning_prefs WHERE key='help_topics'",
    'people': "SELECT value FROM enrich_prefs WHERE key='people'",
    'directory': "SELECT value FROM fleet_meta WHERE key='directory'",
    'rule': 'SELECT rule FROM fleet_rules WHERE fleet=? AND member_id=? AND kind=?',
    'network': "SELECT value FROM fleet_meta WHERE key='network'",
}


def _get(db, what, args=()):
    try:
        row = db.execute(READS[what], args).fetchone()
    except sqlite3.Error:
        return None
    return row[0] if row else None


def pref(db, key):
    """One of the owner's own settings, as its stored value ('on'/'off', or a choice such as meet_asks')."""
    default = OWN[key][0]
    if key in OWN_PREFS:
        value = _get(db, 'pref', (key,))
        return value if value in OWN[key] else default
    if key == 'learnings':
        return 'off' if _get(db, 'offer') == 'off' else 'on'
    if key == 'help_topics':
        return 'off' if _get(db, 'help_topics') == 'off' else 'on'
    return 'off' if _get(db, 'people') == 'off' else 'on'


def set_pref(db, key, value, keep=False):
    if key not in OWN or value not in OWN[key]:
        raise ValueError('Unknown setting')
    if key in OWN_PREFS:
        db.execute(SCHEMA)
        db.execute('INSERT INTO security_prefs(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value', (key, value))
    elif key == 'learnings':
        db.execute('CREATE TABLE IF NOT EXISTS team_learning_prefs(key TEXT PRIMARY KEY,value TEXT NOT NULL)')
        db.execute("INSERT INTO team_learning_prefs(key,value) VALUES('offer',?) ON CONFLICT(key) DO UPDATE SET value=excluded.value", (value,))
        if value == 'off':  # and Send learnings automatically with it: back on means asking each time again
            db.execute("INSERT INTO team_learning_prefs(key,value) VALUES('auto','off') ON CONFLICT(key) DO UPDATE SET value=excluded.value", ())
            db.execute("DELETE FROM team_learning_prefs WHERE key='auto_personal'", ())  # and an earlier choice with it
    elif key == 'help_topics':
        import help_topics
        help_topics.set_on(db, value == 'on', keep=keep)  # off also deletes what waits to be sent, unless keep
    else:
        db.execute('CREATE TABLE IF NOT EXISTS enrich_prefs(key TEXT PRIMARY KEY,value TEXT NOT NULL)')
        db.execute("INSERT INTO enrich_prefs(key,value) VALUES('people',?) ON CONFLICT(key) DO UPDATE SET value=excluded.value", (value,))
    grant_history.note(db, 'security', 'owner', 'security_levels.set_pref')  # a record only (machine/grant_history.py)


# -- the directory: Work Fleets and their level
def directory(db):
    try:
        raw = _get(db, 'directory')
        found = json.loads(raw) if raw else {}
    except ValueError:
        found = {}
    return [f for f in (found.get('fleets') or []) if isinstance(f, dict)] if isinstance(found, dict) else []


def fleet_level(group):
    """A Fleet's level as its directory entry says (only Work Fleets have one); anything else is Standard."""
    if not isinstance(group, dict) or group.get('kind') != 'work':
        return 'standard'
    level = (group.get('security') or {}).get('level') if isinstance(group.get('security'), dict) else None
    return 'careful' if level == 'careful' else 'standard'


def careful_fleets(db):
    return [f for f in directory(db) if fleet_level(f) == 'careful']


def group_ref(db, kind):
    return next((f.get('id') for f in directory(db) if f.get('kind') == kind and f.get('id')), None)


# -- what applies (the owner's own setting, and any Work Fleet floor)
def notify_text(db, work=False):
    """Phone notifications show the card's text: off by the owner's own choice, or for a work card in a Careful Fleet."""
    return pref(db, 'notify_text') == 'on' and not (work and careful_fleets(db))


def save_logins(db):
    return pref(db, 'save_logins') == 'on'


def people_lookup(db):
    return pref(db, 'people_lookup') == 'on' and not careful_fleets(db)


def clamp(level, rule, details):
    """A rule as it applies under a Fleet's level: Careful has no Always and no names."""
    if level != 'careful':
        return rule, details
    return ('ask' if rule == 'always' else rule), False


# -- the owner's own level
def _rule(db, ref, kind, default):
    return _get(db, 'rule', (ref, ALL, kind)) or default


def current(db):
    """{key: value} of every setting the owner's level covers, as it is now (Family and Friends only when in one)."""
    out = {k: pref(db, k) for k in OWN}
    for kind, refs, table in (('family', FAMILY, 'family'), ('friends', FRIENDS, 'friends')):
        ref = group_ref(db, kind)
        if ref:
            out.update({f'{table}_{k}': _rule(db, ref, k, values[0]) for k, values in refs.items()})
    return out


def values(level, now):
    """What a level sets for each of these settings. Standard leaves what goes to the team as it is now."""
    i = LEVELS.index(level)
    table = {**{k: v[i] for k, v in OWN.items()}, **{'family_' + k: v[i] for k, v in FAMILY.items()},
             **{'friends_' + k: v[i] for k, v in FRIENDS.items()}}
    return {k: now[k] if level == 'standard' and k in TEAM else table[k] for k in now}


def label(db):
    now = current(db)
    return next((level for level in LEVELS if values(level, now) == now), 'custom')


def apply(db, level):
    """Sets the owner's own settings the level covers, and returns the Family and Friends rules still to set, as
    [(group id, kind, rule)]: the caller sets them the way the dashboard does (fleet.Fleet.set_rule), after this
    transaction, so waiting questions settle as they would."""
    if level not in LEVELS:
        raise OwnerError('A level is Standard or Careful')
    now = current(db)
    want = values(level, now)
    network_follow(db)
    rules = []
    for key in (k for k in now if now[k] != want[k]):
        if key in OWN:
            set_pref(db, key, want[key])
        else:
            group, kind = key.split('_', 1)
            rules.append((group_ref(db, group), kind, want[key]))
    return rules


def network_follow(db):
    """The Network's discovery switches follow the level again: the owner's earlier choice is let go, and the Machine's
    next Network round (discovery.Discovery.network_defaults) sets them to the level's default."""
    raw = _get(db, 'network')
    try:
        found = json.loads(raw) if raw else None
    except ValueError:
        found = None
    if isinstance(found, dict):
        db.execute("UPDATE fleet_meta SET value=? WHERE key='network'", (json.dumps({**found, 'chosen': []}),))


def view(db):
    """Settings, Security: the owner's level, what it covers now, and each Work Fleet's level."""
    now = current(db)
    return {'level': label(db), 'settings': now,
            'careful': values('careful', now), 'standard': values('standard', now),
            'fleets': [{'id': f.get('id'), 'name': str(f.get('name') or 'Work Fleet')[:80], 'level': fleet_level(f)}
                       for f in directory(db) if f.get('kind') == 'work'],
            'floor': bool(careful_fleets(db))}


# ------------------------------------------------------------------ a restore that couldn't read its journal

RESTORE_HOLD = 'restore_hold'  # fleet_meta: {fleet: {kind: 'setting' or 'set'}}, through the Fleet's own set_meta


def hold_for_restore(found, fleet, kind, setting=True):
    """A restore with no journal it can read (backup.restrict): a Fleet's ask that follows the Team Graph, which takes
    Always or Never only, stops following it while the restore sets Ask me first (setting), and after that while Ask
    me first is still its rule (Fleet.follows_graph, restore_held)."""
    ref, held = found.ref(fleet), dict(found.meta(RESTORE_HOLD) or {})
    found.set_meta(RESTORE_HOLD, {**held, ref: {**(held.get(ref) or {}), kind: 'setting' if setting else 'set'}})


def restore_held(found, fleet, kind):
    """Whether a restore holds this ask at Ask me first. A rule the owner sets since (Always or Never, or Put back under
    Backup) ends it: the ask follows the Team Graph again."""
    ref = found.ref(fleet)
    state = ((found.meta(RESTORE_HOLD) or {}).get(ref) or {}).get(kind)
    if state != 'set':
        return state == 'setting'
    with found.connect() as db:
        row = db.execute('SELECT rule FROM fleet_rules WHERE fleet=? AND member_id=? AND kind=?', (ref, '*', kind)).fetchone()
    return bool(row) and row[0] == 'ask'
