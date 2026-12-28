"""The trial of a model none of us checked (machine/engine/trial.py), by itself: on a self-hosted Machine where our own engine is the default
(feature_flags.first), for the models its work runs on, at a moment nobody uses The Machine. Until it passed, OpenClaw does the work.

It uses the owner's own key or plan, so it costs at most machine/engine/trial_price.py's LIMIT, and: once per model and address, never again after a pass. One that failed gets one more try, with
the next release (or a day later when the provider was busy or slow), and that is all; another model starts anew. What cost nothing,
as the provider refused the key or couldn't be reached, isn't counted: an hour later, then once a day. Each try is written down before
it starts, so an app that is stopped in the middle doesn't begin over and over. Settings, Model says what will be tried, when it was
and what came of it (view), with a button for the whole trial, without that limit (whole)."""
from __future__ import annotations

import datetime as dt
import threading

import model_check
import timeutil
from machine import faults, feature_flags, notify, openclaw_off, openclaw_switch
from machine.engine import claude_program, route as routes, thinking, trial

LAYER = 4
MOST = 2  # tries of one model that asked it something
SOON, LATER = dt.timedelta(hours=1), dt.timedelta(days=1)
IDLE = 600  # seconds since the owner last touched a dashboard
FREE = ('usage_limited', 'auth_failed', 'unreachable', 'sign_in', 'no_program', 'engine')  # nothing was answered, so nothing was paid
PASSING = ('rate_limited', 'timed_out', 'provider_error', 'stopped')  # may be better tomorrow

_one = threading.Lock()  # one trial at a time


def on(config):
    return feature_flags.first(config) and feature_flags.on(config, 'own_loop') and not openclaw_off.on(config)


def due(row, release, now):
    """Whether this model may be tried now. row: what trial.py kept of it, {} without a try."""
    if not row:
        return True
    code, age = row.get('why'), now - dt.datetime.fromisoformat(row['at'])
    if code in FREE:
        return age >= (SOON if row.get('free', 1) < 2 else LATER)
    if code == 'dear' or row.get('tries', 1) >= MOST:
        return False
    return code in PASSING and age >= LATER or bool(release) and release != row.get('release')


def waiting(config, now=None):
    """[(ref, way)] of the models in use that are to be tried now."""
    release, now = faults.running_release(), now or timeutil.clock()
    ways = [(ref, way) for ref in openclaw_switch.used_models(config) if (way := routes.untried(config, *ref.split('/', 1)))]
    return [(ref, way) for ref, way in ways if due(trial.row(config, way), release, now)]


def quiet(db, now=None):
    """A moment to do it: nobody at a dashboard, no work going on, and not in the night, when the backup and the rest of the night's work run."""
    now = now or timeutil.clock()
    start, end = timeutil.quiet_hours()
    hour = now.astimezone(timeutil.local_tz()).hour
    night = start <= hour < end if start < end else hour >= start or hour < end
    return not (night or notify.active() or now.timestamp() - notify.last_seen() < IDLE or openclaw_switch.running(db))


def step(config, connect, engine=None, now=None):
    """Tries at most one model. Its code ('' when it passed), or None when there was nothing to try now."""
    if not on(config):
        return None
    ways = waiting(config, now)
    if not ways:
        return None
    with connect() as db:
        if not quiet(db, now):
            return None
        ways = [found for found in ways if not model_check.away(model_check.last(db), found[0].split('/')[0], timeutil.now())]
    if not ways:  # its provider is down: a try now says nothing of the model and would count as one
        return None
    if not _one.acquire(blocking=False):
        return None
    try:
        return _step(config, ways[0][1], engine)
    finally:
        _one.release()


def whole(config, ref, engine=None):
    """The owner's press: the whole trial of this model, whatever it costs. Its code, '' when it passed; None while another one runs.
    One that passed before stays so."""
    way = routes.on_claude(config, *ref.split('/', 1)) or routes.way_to(config, *ref.split('/', 1))
    if not way or not _one.acquire(blocking=False):
        return None
    try:
        before = trial.row(config, way)
        code = trial.run(config, way, engine)
        if code and code not in trial.PASSES_BY and not trial.known(config, way):  # it counts as one of its tries
            trial.keep(config, way, {'ok': False, 'why': code, 'tries': before.get('tries', 0) + 1, 'release': faults.running_release()})
        return code or ''
    finally:
        _one.release()


def _step(config, way, engine):
    before, release = trial.row(config, way), faults.running_release()
    tries, free = before.get('tries', 1 if before else 0), before.get('free', 0)
    trial.keep(config, way, {'ok': False, 'why': 'stopped', 'tries': tries + 1, 'free': free, 'release': release})
    code = trial.run(config, way, engine, by_itself=True)
    if code:
        cost = code not in FREE
        trial.keep(config, way, {'ok': False, 'why': code, 'tries': tries + cost, 'free': free + (not cost), 'release': release})
    return code or ''


def view(config):
    """[{'model', 'state': 'waits', 'passed', 'failed' or 'dear', 'at', 'why', 'unsearched', 'looked_with', 'uses': 'key', 'plan' or 'home'}] for Settings, Model: the models in use
    that none of us checked. Nothing on a hosted Machine."""
    if not on(config):
        return []
    found = []
    for ref in openclaw_switch.used_models(config):
        way = routes.on_claude(config, *ref.split('/', 1)) or routes.way_to(config, *ref.split('/', 1))
        if not way or way.checked():
            continue
        row = trial.row(config, way)
        # Not a word about a failure that says nothing of the model: it is tried again by itself
        known = trial.known(config, way)
        state = 'passed' if known else 'waits' if not row or row.get('ok') or row.get('why') in (*FREE, 'stopped') else 'dear' if row.get('why') == 'dear' else 'failed'
        if state == 'waits' and way.effort == thinking.ELSEWHERE:  # a thinking level only OpenClaw can place
            continue
        found.append({'model': ref, 'state': state, 'uses': 'plan' if way.api == claude_program.API else 'key' if way.key else 'home',
                      **({'at': row['at']} if state != 'waits' else {}), **({'why': row.get('why')} if state == 'failed' else {}),
                      **({'unsearched': True} if state == 'passed' and 'search' in (row.get('skipped') or ()) and not known.searches() else {}),
                      **({'looked_with': row.get('looked_with') or trial.looked_beside(config, way)} if state == 'passed' and (row.get('looked_with') or 'search' in (row.get('skipped') or ()) and known.searches()) else {})})
    return found
