"""A kind of work that failed twice in a row in our own engine, for a reason of ours, goes to OpenClaw where that is on. Our engine gets it
again after a day (one more failure then, and it is OpenClaw's for another day) and with the next version, which starts counting anew.

A to-do is tried again by itself, so its failures count once: it takes two different to-dos, or one bad to-do would send them all there.

Only while nobody chose the engine themselves: it is the default on a self-hosted Machine, and an `own_loop` in config.json always wins.
Nothing of this is kept apart: how the last runs ended is in runtime_runs, so it is the same after a restart.

It says only where a next run starts. What failed is started again, or not, by who asked for it, as always. Two other ways to OpenClaw
stay as they are: a single run the engine couldn't start (Runner.start, host.DEATHS), and the review after a failed one (Runner.reviews)."""
import datetime as dt
import logging

from machine import feature_flags
from machine.engine import sessions

LAYER = 3
LOG = logging.getLogger('personal-assistant')
WORK = ('preparation', 'review', 'routine', 'profile', 'skills')  # what OpenClaw can do too; a one-shot call has other ways of its own
FOR = dt.timedelta(days=1)
NOT_SAVED = 'not_saved'  # a to-do's run that ended well but left it without a result
# How a run ends when its model gave no answer (ELSEWHERE in engine/src/run.rs): a limit, an ended sign-in, no internet, the provider down
NO_ANSWER = {'rate_limited', 'usage_limited', 'auth_failed', 'not_eligible', 'no_model', 'provider_error', 'connection_error'}
NOT_OURS = {*NO_ANSWER, sessions.HANDED_OVER, 'cut_off'}  # cut_off: the app or the computer stopped in the middle
LOOKED_AT = 20  # its last runs, for two that count
TODO = '(SELECT suggestion_id FROM preparation_runs WHERE job_id=runtime_runs.id)'


def failed(status, error):
    """Whether a run that ended so failed for a reason of ours. None: it says nothing, one way or the other."""
    if status == 'aborted' or error in NOT_OURS or status == 'lost' and not error:  # somebody's Stop; a run the app came back too late for
        return None
    return error == NOT_SAVED if status == 'ok' else True


def since(db, kind):
    """When the last failure began, once two in a row count; None when they don't. Of this version's runs only."""
    came = db.execute("SELECT at FROM milestones WHERE name='preparation_version'").fetchone()
    first = todo = None
    of = TODO if kind == 'preparation' and db.execute('PRAGMA table_info(preparation_runs)').fetchone() else 'NULL'
    for at, status, error, whose in db.execute(f'SELECT at,status,error,{of} FROM runtime_runs WHERE kind=? AND status IS NOT NULL ORDER BY rowid DESC LIMIT ?', (kind, LOOKED_AT)):
        if came and at < came[0]:
            return None
        found = failed(status, error)
        if found is False:
            return None
        if found and first and (whose is None or whose != todo):  # a run whose to-do isn't known counts by itself
            return first
        if found and not first:
            first, todo = at, whose
    return None


def until(db, config, kind, now):
    """Until when this kind is OpenClaw's; None when it is ours. Whether OpenClaw is there is the caller's to know."""
    if kind not in WORK or not feature_flags.ours_by_default(config):
        return None
    at = since(db, kind)
    ends = at and dt.datetime.fromisoformat(at) + FOR
    return ends if ends and ends > now else None


def shown(db, config, now):
    """For Settings, Model: the kinds of work OpenClaw does for now."""
    return [kind for kind in WORK if until(db, config, kind, now)]
