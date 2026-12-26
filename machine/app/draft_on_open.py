"""The draft is written when the owner opens a to-do that waits for a reply (`draft_on_open`, off by default; it needs
`one_turn_replies`): the page says so once they have stayed on it for a moment (draft_on_open, below), and the run is the
one a Do it of theirs would get, in its one-turn way only (one_turn.py). Nothing is sent, no tool runs, no browser opens.

- When: machine/store/open_drafts.py says whether this to-do may have one now, once per state of it. Not with Careful, not
  while usage is held back (ahead_pause: the plan's windows, Included AI's month), at most DAILY a day, inside the day's
  room for drafts ahead without the part kept for pressing work (on Included AI: while its month has room for the turn,
  ahead_budget.open_room), and only when a run can start at once.
- A try that failed (an answer we couldn't read, a provider error, no place in time) doesn't use up the to-do's one try:
  the next opening may try again, open_drafts.TRIES times in all. A turn that says it needs more does.
- It is a draft ahead in every other way: its own decision, never the owner's press, no notification.
- Do it pressed meanwhile joins it: the same run goes on, now theirs (Store._decide).
- When the turn says it needs the full run, thinks it is done already, or doesn't answer, the to-do is as it was and Do it
  works as always (open_draft_ended). Only when they pressed meanwhile does the full run follow.
- Leaving the to-do changes nothing: the draft is there next time."""
import datetime as dt
import re

from machine.people import follow_ups
from machine import chatgpt_plan
from machine.app import one_turn
from machine.config import LOG
from machine.owner_error import OwnerError
from machine.store import ahead_budget, open_drafts
from machine.timeutil import now

CONFIG = 'draft_on_open'


class DraftOnOpenApp:
    ACTIONS = {'draft_on_open': 'draft_on_open_action'}

    def draft_on_open_action(self, name, args, owner_dashboard=False):
        """The owner has this to-do open on their dashboard. {'on': False}: the page needn't say so again."""
        if not owner_dashboard:
            raise OwnerError('Open the dashboard for this')
        if self.config.get(CONFIG) is not True or self.config.get(one_turn.CONFIG) is not True:
            return {'on': False}
        sid = str(args.get('id') or '')
        started = not args.get('automated') and bool(re.fullmatch(r'[a-f0-9]{16}', sid)) and self.open_draft(sid)
        return {'on': True, 'started': bool(started)}

    def open_draft(self, sid):
        """Start this to-do's draft when it may have one now. True when it started."""
        stamp = now()
        with self.store.connect() as db:
            key = open_drafts.decision(db, sid, stamp)
            if not key or follow_ups.careful(db) or not self.store.first_magic_done(db) or not self.open_draft_room(db, stamp):
                return False
        if self.ahead_pause(job='open:' + sid) or not self.open_draft_reply(sid):
            return False
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if open_drafts.decision(db, sid, stamp) != key or not self.open_draft_room(db, stamp):
                return False  # opened twice at once, or a press came first
            self.store.start_ahead(db, sid, key)
        self.status_written(sid)  # the page's next status shows it
        LOG.info('draft on opening started')
        return True

    def open_draft_room(self, db, stamp):
        """Room in the day, and a place for its run right now."""
        since = (dt.datetime.fromisoformat(stamp) - dt.timedelta(days=1)).isoformat()
        per_day, why = self.ahead_per_day()
        if why == 'included_budget':  # a turn on the main model, not a run on the drafts model: not in what those are paced by
            room = ahead_budget.open_room((getattr(self, 'included_budget_seen', None) or (None, None))[1], dt.datetime.fromisoformat(stamp).timestamp())
        else:
            room = self.store.ahead_started_room(db, per_day - ahead_budget.held(per_day))
        waiting, going = db.execute("SELECT coalesce(sum(status='queued'),0),coalesce(sum(status!='queued'),0) FROM preparations p "
                                    "WHERE status IN ('starting','running') OR status='queued' AND (retry_at IS NULL OR retry_at<=?)", (stamp,)).fetchone()
        return (waiting + going < int(self.config.get('preparation_concurrency', 3)) and open_drafts.spent(db, since) < open_drafts.DAILY
                and room)

    def open_draft_reply(self, sid):
        """Whether its newest message waits for a reply that can be written here: theirs, answerable, no files on any."""
        with self.store.connect() as db:
            found = open_drafts.newest(db, sid)
        if not found or any(meta.get('attachments') for _, meta in found):
            return False
        try:
            return self.message_reply_target({'event': found[0][0]})[1]['reply'] == 'reply'
        except (OwnerError, ValueError):
            return False

    def open_draft_alone(self, job):
        """This run is a draft on opening, and nobody pressed Do it on it."""
        if not open_drafts.mine(job.get('decision_id')):
            return False
        with self.store.connect() as db:
            return bool(db.execute('SELECT early FROM suggestions WHERE id=?', (job['suggestion_id'],)).fetchone()[0])

    def open_draft_ended(self, job):
        """After the one turn didn't do it (one_turn.py False): True when this was a draft on opening, which never goes on
        as a full run by itself."""
        if not open_drafts.mine(job.get('decision_id')):
            return False
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            found = open_drafts.put_back(db, job['job_id'], now(), failed=bool(job.get('turn_failed')))
        if found and found != 'back':  # they pressed Do it meanwhile: the full run, with no second try of the turn
            if not chatgpt_plan.limited(self.config):  # at the plan's limit the turn says so, and no full run starts
                self.one_turn_never(found)
            self.store.preparation_wake.set()
        LOG.info('draft on opening ended result=%s', 'full_run' if found and found != 'back' else found or 'moved_on')
        return True

    def open_drafts_settle(self, db):
        stamp = now()
        open_drafts.settle(db, (dt.datetime.fromisoformat(stamp) - dt.timedelta(seconds=open_drafts.WAIT_SECONDS)).isoformat(), stamp)
