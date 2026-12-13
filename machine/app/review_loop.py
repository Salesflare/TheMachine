"""Guards against a review that runs again and again on the same batch (App.review_step, App.review_end).

2026-12: a batch held a note too long for the batched calls to read whole, so each run handed it to an agent turn. The
agent turn couldn't reach its tools and ended with "Done." without finishing the claim. The runtime called that ok, so
there was no failure backoff. The claim went back as retryable and the next run resumed it a minute later, about 35
runs an hour on the same batch, for hours, until the routines were starved for tokens. Nothing reached the error
reports.

Three guards:
- A run that ends ok but leaves its claim unfinished is a review loop: ERROR in the log and the error reports
  (unfinished). Its claim is marked review_not_finished, counts as a failure on the batch (review_split), and its next
  batched run no longer hands a body it can't read whole to an agent turn (batch_review.batch_read): that message is
  deferred, so it is set aside after SET_ASIDE_AFTER until it changes.
- Resuming the same claim backs off: 1, 2, 4... minutes by its attempts, up to max_retry_seconds (resume_gap).
- At most RUNS_PER_HOUR regular runs start in an hour (over_cap). Past that, none starts until the hour has room, and
  ERROR goes to the log and the error reports once an hour. The first look, its digging and the owner's Review now are
  not counted or held."""
import datetime as dt

import error_feed
from machine.config import LOG

RUNS_PER_HOUR = 20  # usually 2-5 an hour; a board being sorted runs a minute apart for a few runs
UNFINISHED = 'review_not_finished'  # the claim's last_error once an ok run left it unfinished (Store.review_failed's class)
HERE = 'machine/app/review_loop.py'


def resume_gap(attempts, settings):
    """The gap before resuming a claim that has run `attempts` times: 1, 2, 4... minutes, up to max_retry_seconds."""
    return min(settings.get('retry_seconds', 60) * 2 ** max((attempts or 1) - 1, 0), settings.get('max_retry_seconds', 1800))


def runs_last_hour(db, stamp):
    """Regular review runs started in the hour before `stamp`: not the first look's (window_hours, promising) or a preview."""
    since = (stamp - dt.timedelta(hours=1)).isoformat()
    return db.execute('SELECT count(*) FROM review_runs WHERE started_at>=? AND window_hours IS NULL AND coalesce(promising,0)=0 '
                      'AND coalesce(preview,0)=0', (since,)).fetchone()[0]


def over_cap(db, stamp, settings):
    """Whether RUNS_PER_HOUR (review_worker max_runs_per_hour) regular runs started in the last hour."""
    return runs_last_hour(db, stamp) >= int(settings.get('max_runs_per_hour') or RUNS_PER_HOUR)


def report(db, kind, message, function, version=None):
    """ERROR in the log and the error reports (source review): fixed words of this code, never a message's text."""
    LOG.error('review loop %s: %s', kind, message)
    error_feed.record(db, 'review', 'ReviewLoop.' + kind, message, HERE, function, None, version)


def unfinished_claim(db, run_id):
    """The claim a run left running or retryable (its id), or None."""
    row = db.execute("SELECT id FROM analyses WHERE owner_run=? AND status IN ('running','retryable') LIMIT 1", (run_id,)).fetchone()
    return row[0] if row else None
