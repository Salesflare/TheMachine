"""How long a start that is ready waits for the quick first try at its draft (one_turn.py, one_turn_change.py): with
`quick_try_wait` on (off by default) at most WAIT seconds, when somebody waits for it. Then the full run goes, and nothing of the try's late answer
is shown, saved or learned from. A draft made ahead, or as a to-do opens, keeps nobody waiting: its try gets the time it had."""
import threading
import time

from machine import feature_flags
from machine.store import open_drafts

FLAG = 'quick_try_wait'
WAIT = 7.0  # the tries that worked had their answer within this, those with a lookup too; at 4 most of them would have been given up


class TooSlow(Exception):
    """The time was over: the full run goes."""


def waits(config, job):
    """The seconds this ready start still waits, or None: as long as the try itself takes."""
    return WAIT if feature_flags.on(config, FLAG) and not job.get('ahead') and not open_drafts.mine(job.get('decision_id')) else None


class Try:
    """One try, from the moment its start was ready. Without a limit everything goes as if this weren't here."""

    def __init__(self, seconds):
        self.until = None if seconds is None else time.monotonic() + seconds
        self.lock, self.over = threading.Lock(), False

    def left(self):
        return None if self.until is None else max(0.0, self.until - time.monotonic())

    def run(self, work, *args):
        """What the work gives, when that is there in time; else TooSlow, and whatever it still gives is dropped."""
        if self.until is None:
            return work(*args)
        ended, given = threading.Event(), {}

        def go():
            try:
                given['value'] = work(*args)
            except Exception as error:  # noqa: BLE001 - raised below, where it is waited for
                given['error'] = error
            ended.set()
        if self.left():
            threading.Thread(target=go, name='quick-try', daemon=True).start()
            ended.wait(self.left())
        if not ended.is_set():
            with self.lock:
                self.over = True
            raise TooSlow
        if 'error' in given:
            raise given['error']
        return given['value']

    def tell(self, say, *args):
        """Say this of the try, unless it was given up."""
        with self.lock:
            if not self.over:
                say(*args)
