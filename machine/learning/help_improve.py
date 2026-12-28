"""Settings, Security, Help improve The Machine: one switch for what goes to The Machine team by itself.

Five things go, each kept, checked and turned off where it always was: learnings (team_learnings offer), sending them
without asking (auto), votes on other Machines' learnings (vote), the topics Help is asked about (help_topics.py) and
error reports (error_feed.py). This switch only writes those five, so every place that sends still asks its own.

A no stays a no, per kind:
- Off turns all five off, and marks which were off, or Ask me first, before it (`no_<kind>` in team_learning_prefs).
- On again turns on what wasn't marked. A marked one stays as the owner had it, until they press Turn all on.
- With all five off one by one there is nothing else to turn on: the owner's own press on the switch turns on all.
Nothing here runs by itself: an update, a restore or a security level never turns one of them on."""
from __future__ import annotations

import help_topics
from machine import error_feed, grant_history
from machine.learning import team_learnings

KINDS = ('learnings', 'auto', 'vote', 'help', 'errors')
OWN = tuple(k for k in KINDS if k != 'auto')  # auto is how learnings go, not a kind of its own
MARK = 'no_'  # team_learnings.GRANT_PREFS lists them, so a restore keeps them (machine/grant_history.py)


def state(db):
    """{kind: 'on', 'ask' or 'off'} as it is stored."""
    team_learnings.ensure(db)
    return {'learnings': 'on' if team_learnings.offer_on(db) else 'off', 'auto': 'on' if team_learnings.auto_chosen(db) else 'off',
            'vote': team_learnings.vote_mode(db), 'help': 'on' if help_topics.on(db) else 'off', 'errors': 'on' if error_feed.on(db) else 'off'}


def anything(now):
    return any(now[k] != 'off' for k in OWN)


def marks(db):
    """What the owner had off or on Ask me first before they turned the switch off: {kind: 'off' or 'ask'}."""
    found = {k: team_learnings.pref(db, MARK + k) for k in KINDS}
    found = {k: v for k, v in found.items() if v in ('off', 'ask')}
    return {} if all(found.get(k) == 'off' for k in OWN) else found


def view(db):
    """For the dashboard: on while anything goes, what doesn't (`off`) and what asks first (`ask`). While the switch
    is off, both say what stays that way when it's turned on. `more`: Turn all on would change something."""
    now, floor = state(db), team_learnings.careful_floor(db)
    on = anything(now)
    said = now if on else {**dict.fromkeys(KINDS, 'on'), **marks(db)}
    ask = [k for k in OWN if said[k] == 'ask' or k == 'learnings' and said[k] == 'on' and (said['auto'] == 'off' or floor)]
    off = [k for k in OWN if said[k] == 'off']
    return {'on': on, 'off': off, 'ask': ask, 'more': bool(on and (off or said['vote'] == 'ask' or said['auto'] == 'off' and not floor))}


def _mark(db, kind, value):
    if value == 'on' and team_learnings.pref(db, MARK + kind) is None:
        return
    team_learnings.set_pref(db, MARK + kind, value)


def _set(db, wanted):
    team_learnings.set_offer(db, wanted['learnings'] == 'on')
    if wanted['learnings'] == 'on' and wanted['auto'] == 'on' and not team_learnings.careful_floor(db):
        team_learnings.set_auto(db, True)
    elif wanted['auto'] == 'off':
        team_learnings.set_auto(db, False)
    team_learnings.set_vote(db, wanted['vote'])
    help_topics.set_on(db, wanted['help'] == 'on')
    error_feed.set_on(db, wanted['errors'] == 'on')
    grant_history.note(db, 'learnings', 'owner', 'help_improve.set_on')  # a record only


def set_on(db, on, everything=False):
    """The owner's own press. everything: Turn all on, also what they had off or on Ask me first."""
    now = state(db)
    if not on:
        if anything(now):  # off already: what was marked stays marked
            for kind in KINDS:
                _mark(db, kind, now[kind])
            _set(db, dict.fromkeys(KINDS, 'off'))
    elif everything:
        for kind in KINDS:
            _mark(db, kind, 'on')
        _set(db, dict.fromkeys(KINDS, 'on'))
    elif not anything(now):  # on already: a page that didn't know yet never turns on a separate no
        _set(db, {**dict.fromkeys(KINDS, 'on'), **marks(db)})
    return view(db)
