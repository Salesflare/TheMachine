"""How the runs of a preparation step go: each start on a thread of its own, so a press never waits behind the start
before it (putting one together and handing it to the Gateway takes 10 to 40 seconds; five presses in a row once waited
minutes for each other), and a press looked at right away instead of at the worker's next round. A part of
machine/app/preparation.py's step; without the service (`prep_apart` unset: tests, tools) everything runs in order on
the caller's thread, as before."""
import os
import threading

from machine.config import LOG
from machine.faults import loop_failed
from machine.timing import round_connections

OWNER_EXTRA = 2        # runs the owner asked for may go this far over preparation_concurrency; background work never
RESEND_PAUSES = (0, 5)  # seconds before a start whose call timed out is sent again, under the same key


def owner_limit(limit, cores=None):
    """How many runs may go at once when the next is one the owner asked for: some over `limit`, so prepared-ahead and
    follow-up work never fills every place. One more on a small Machine; a limit of 0 or 1 stays as it was set."""
    return limit if limit < 2 else limit + (OWNER_EXTRA if (cores or os.cpu_count() or 1) >= 4 else 1)


def side_by_side(cores=None):
    """How many starts are put together at once: mostly waiting (the disk, embeddings, the Gateway), so two also on a
    small Machine, at most four."""
    return max(2, min(4, (cores or os.cpu_count() or 1) // 2))


class PrepStartsApp:
    """Mixed into PreparationApp: which jobs a thread has in hand, the start threads and the press thread."""

    prep_apart = False  # set by App.serve

    def _prep(self, name, make):
        return self.__dict__.setdefault(name, make())

    def prep_lock(self):
        """Held while a step picks what starts: the worker's round and a press never pick at the same time."""
        return self._prep('_prep_lock', threading.RLock)

    def prep_in_hand(self):
        """Job ids whose start is being put together or sent now: nothing checks, stops or starts them meanwhile."""
        return self._prep('_prep_in_hand', set)

    def run_preparations(self, jobs, runner):
        for job in jobs:
            if job['job_id'] in self.prep_in_hand():
                continue
            if self.prep_apart and job['status'] != 'running':
                self.prep_in_hand().add(job['job_id'])
                threading.Thread(target=self._prep_start, args=(job, runner), name='preparation-start', daemon=True).start()
            else:
                self._prep_run(job, runner)

    def _prep_run(self, job, runner):
        try:
            with round_connections():  # a start reads some 45 times on this thread: one connection, not one each
                self.preparation_run_step(job, runner)
        except Exception as error:  # noqa: BLE001 - one to-do's failure never stops the others
            loop_failed(LOG, 'preparation', error)

    def _prep_start(self, job, runner):
        try:
            with self._prep('_prep_places', lambda: threading.BoundedSemaphore(side_by_side())):
                self._prep_run(job, runner)
        finally:
            self.prep_in_hand().discard(job['job_id'])

    def resend(self, request, runner, again):
        """The start sent, and sent again at once while the Gateway's answer times out: it was busy, and may have taken
        the start already. The same key and content, so a run that did start is confirmed, never started twice."""
        if self.prep_apart and not again():  # stopped or snoozed while it was put together: it never starts
            return {'status': 'unavailable', 'reason': 'other'}
        result = runner(request)
        for pause in RESEND_PAUSES:
            if result.get('status') != 'unavailable' or result.get('reason') != 'timeout' or self.stop.wait(pause) or not again():
                break
            result = runner(request)
        return result

    def preparation_ended(self, job_id):
        """Our own engine says a run is over: settled now, not when the worker looks at it again (after a save, 10 seconds
        later), as the owner's next message on that to-do waits for it."""
        self._prep('_prep_ended', set).add(job_id)
        self.store.preparation_wake.set()

    def settle_ended(self):
        ended = self._prep('_prep_ended', set)
        while ended:
            job_id = ended.pop()
            with self.store.connect() as db:
                job = db.execute("SELECT p.*,s.status suggestion_status FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id "
                                 "WHERE p.job_id=? AND p.status='running'", (job_id,)).fetchone()
                if not job:  # it saved: only its run is still open
                    db.execute('UPDATE preparation_runs SET retry_at=NULL WHERE job_id=? AND finished_at IS NULL', (job_id,))
            if job:
                self.run_preparations([dict(job)], self.preparation_gateway)
            else:
                self.stop_stale_runs(self.preparation_gateway)

    def preparation_press_worker(self):
        """A run queued by a press starts now, whatever the worker's round is busy with. Queued ones are noticed once
        their transaction is in (Store.connect)."""
        wake = self.store.preparation_wake
        while not self.stop.is_set():
            if not wake.wait(1):
                continue
            wake.clear()
            try:
                self.settle_ended()
                self.preparation_step(pressed=True)
            except Exception as error:  # noqa: BLE001 - the worker's next round tries again
                loop_failed(LOG, 'preparation', error)
