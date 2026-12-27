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
  reviewed on its start and end (batch_shorten).
  The report says in fixed words (CODES) why the run was an agent turn, how closing the batch went and which kind of AI
  ran it: without them 61 such reports named no cause (2026-12-24). An engine's own run that stops short ends as an
  error (review_not_finished), with the same words.
- Resuming the same claim backs off: 1, 2, 4... minutes by its attempts, up to max_retry_seconds (resume_gap).
- At most RUNS_PER_HOUR regular runs start in an hour (over_cap). Past that, none starts until the hour has room, and
  ERROR goes to the log and the error reports once an hour. The first look, its digging and the owner's Review now are
  not counted or held."""
import datetime as dt

from machine import error_feed
from machine import chatgpt_plan
from machine.config import LOG
from machine.owner_error import OwnerError
import models

RUNS_PER_HOUR = 20  # usually 2-5 an hour; a board being sorted runs a minute apart for a few runs
UNFINISHED = 'review_not_finished'  # the claim's last_error once an ok run left it unfinished (Store.review_failed's class)
HERE = 'machine/app/review_loop.py'
# Everything a report of an unfinished review can say of its cause: whole codes, all known to error_words.py
WHY = {**{part: 'agent_' + part for part in ('sorting', 'fitting', 'backfill', 'boards', 'orgs', 'roles', 'unnamed', 'slipped', 'next_steps')},
       'failed': 'agent_batch_failed', 'learning': 'agent_learning', 'body_unread': 'agent_body_unread', 'no_room': 'agent_no_room'}
REFUSED = ('finish_unread', 'finish_replies', 'finish_waiting', 'finish_left_out', 'finish_expired', 'finish_other_run', 'finish_not_in_batch',
           'finish_shape', 'finish_refused', 'finish_error')
NOT_TRIED = 'finish_not_tried'
AI = ('ai_included', 'ai_claude_plan', 'ai_chatgpt_plan', 'ai_own')
UNKNOWN = 'agent_unknown'  # a run begun before this was kept
CODES = (*WHY.values(), *REFUSED, NOT_TRIED, *AI, UNKNOWN)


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


def ai(config, ref):
    """Which kind of AI answers with this model: Included AI, a Claude or ChatGPT plan, or one of the owner's own (a key, a local model)."""
    if (ref or '').partition('/')[0] == models.INCLUDED:
        return 'ai_included'
    if (ref or '').startswith('claude-cli/') or (ref or '').startswith('anthropic/') and models.claude_plan_route(config):
        return 'ai_claude_plan'
    return 'ai_chatgpt_plan' if ref and (chatgpt_plan.takes(config, ref) or models.oauth_configured(config, ref)) else 'ai_own'


def begun(whys, kind):
    """Why a run is an agent turn (WHY's keys, the first two) and which kind of AI it has, as review_runs.agent_why keeps it."""
    return ' '.join([*(WHY[w] for w in whys[:2]), kind])


def reason(why):
    """WHY's key of the first reason in review_runs.agent_why, or None: a run that was not an agent turn, or a code since gone."""
    first = (why or '').partition(' ')[0]
    return next((key for key, code in WHY.items() if code == first), None)


def refusal(error):
    """A refused finish_analysis as one code: the error's own (`refusal`), else by its type."""
    kept = getattr(error, 'refusal', None)
    return kept if kept in REFUSED else 'finish_refused' if isinstance(error, OwnerError) else 'finish_shape' if isinstance(error, ValueError) else 'finish_error'


def cause(db, run_id):
    """The codes of a run that left its claim open: why it was an agent turn, its AI, and the last refusal of its finish."""
    row = db.execute('SELECT agent_why FROM review_runs WHERE run_id=?', (run_id,)).fetchone()
    claim = db.execute("SELECT refused FROM analyses WHERE owner_run=? AND status IN ('running','retryable') LIMIT 1", (run_id,)).fetchone()
    of, _, code = str(claim and claim[0] or '').partition(' ')
    said = str(row and row[0] or UNKNOWN).split() + [code if of == run_id else NOT_TRIED]
    return ' '.join(w for w in said if w in CODES)


def unfinished_claim(db, run_id):
    """The claim a run left running or retryable (its id), or None."""
    row = db.execute("SELECT id FROM analyses WHERE owner_run=? AND status IN ('running','retryable') LIMIT 1", (run_id,)).fetchone()
    return row[0] if row else None
