"""The owner's press on a to-do (Do it, Done, Not needed, Snooze, a change) answers within a second, also while another
writer holds the database or the service has just started: the press is noted in a small file of its own, carried out on
one thread in the order pressed, and what is not done by ANSWER_SECONDS is answered as noted. The status shows it as
pressed meanwhile (presses_shown). A database that stays locked never fails a press: it goes in once it can. A press a
restart cut off is carried out at the next start (its decision_id makes a second time count once). One that is refused
after it was answered is told on the page that made it (`press_failed`).

A note holds what the page sent, sealed with the message key when messages are, and is deleted once the press is in. It
belongs to the disk it was written on: exports and the built-in backup leave the folder out (inventory.DATA_STAYS), and
one that came back any other way (a hosted Machine's restore copies the whole home) is dropped, never carried out."""
import collections
import contextvars
import datetime as dt
import json
import os
import queue
import sqlite3
import threading
import time
import uuid

from machine.config import LOG
from machine.store import decision_rows
from timeutil import now

ANSWER_SECONDS = 0.7
KEEP_NOTES = 24 * 3600   # seconds a note a restart left is still carried out: an older press is no longer meant
COPIED_SECONDS = 60      # a note's file changed this long after it was written: a copy put back, not the note itself
RETRY_SECONDS = 0.5
SHOWN = {'accept': 'accepted', 'complete': 'completed', 'reject': 'rejected', 'snooze': 'snoozed'}


class Press:
    def __init__(self, args, agent, path=None):
        self.args, self.agent, self.path = args, agent, path
        self.done, self.result, self.error, self.answered = threading.Event(), None, None, False
        self.context = contextvars.copy_context()  # who pressed and where (decision_rows.tapped)


def forget(folder, sealer, todos):
    """The notes of presses on these to-dos, which are deleted, go. One that can't be read is left to the next start."""
    try:
        notes = list(folder.iterdir())
    except OSError:
        return
    for path in notes:
        try:
            data = path.read_bytes()
            about = json.loads(sealer.open_bytes(data) if sealer else data)['args'].get('suggestion_id')
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            continue
        if about in todos:
            path.unlink(missing_ok=True)


class PressesApp:
    ACTIONS = {}  # the web handler sends the dashboard's decide here

    def _presses(self):
        found = self.__dict__.get('presses')
        if found is None:
            found = self.__dict__.setdefault('presses', {'queue': queue.SimpleQueue(), 'lock': threading.Lock(), 'waiting': [],
                                                         'failed': collections.deque(maxlen=20), 'thread': None})
        return found

    def press(self, args, agent=None):
        """Carry out a press: its result, or {'noted': True} with the status it will have when that takes longer.
        Raises what refused it when that is known in time."""
        entry = Press(args, agent)
        self._note_press(entry)
        self._queue_press(entry)
        entry.done.wait(ANSWER_SECONDS)
        with self._presses()['lock']:  # either its end is told here, or on the page's next status
            entry.answered = not entry.done.is_set()
        if entry.answered:
            shown, until = SHOWN.get(args.get('choice')), args.get('snoozed_until')
            return {'noted': True, **({'status': shown} if shown else {}), **({'snoozed_until': until} if until else {})}
        if entry.error:
            raise entry.error
        return entry.result

    def _queue_press(self, entry):
        kept = self._presses()
        with kept['lock']:
            kept['waiting'].append(entry)
            kept['queue'].put(entry)
            if kept['thread'] is None or not kept['thread'].is_alive():
                kept['thread'] = threading.Thread(target=self._press_run, name='presses', daemon=True)
                kept['thread'].start()

    def _press_run(self):
        kept = self._presses()
        while True:
            try:
                entry = kept['queue'].get(timeout=3)
            except queue.Empty:
                if self.stop.is_set():  # ends with the service; a press still noted is carried out at its next start
                    return
                continue
            begun = time.monotonic()
            try:
                entry.result = entry.context.run(self._press_in, entry)
            except Exception as error:  # noqa: BLE001 - told to the page: in its answer, or by its next status
                entry.error = error
            self.status_written(entry.args.get('suggestion_id'))  # before it stops showing as pressed: no status from before it may follow
            with kept['lock']:
                entry.done.set()
                kept['waiting'].remove(entry)
                if entry.error and entry.answered:
                    known = isinstance(entry.error, ValueError)
                    LOG.warning('noted press not carried out error=%s', type(entry.error).__name__)
                    kept['failed'].append({'id': str(entry.args.get('decision_id') or ''), 'error': str(entry.error) if known else ''})
            if entry.answered:
                LOG.info('press noted first choice=%s carried_out=%.1fs', str(entry.args.get('choice'))[:20], time.monotonic() - begun)
            self._forget_note(entry)

    def _press_in(self, entry):
        while True:
            try:
                with decision_rows.tapped(entry.args, entry.agent):
                    return self.action('decide', entry.args, owner_dashboard=True)
            except sqlite3.OperationalError as error:
                if 'locked' not in str(error) and 'busy' not in str(error) or self.stop.wait(RETRY_SECONDS):
                    raise

    # The notes

    def _press_dir(self):
        return self.store.path.parent / 'presses'

    def _note_press(self, entry):
        """The press on disk before anything waits for the database. A note that can't be written (a full disk) leaves it
        to this process."""
        data = json.dumps({'args': entry.args, 'agent': entry.agent, 'at': time.time()}, ensure_ascii=False).encode()
        try:
            folder = self._press_dir()
            folder.mkdir(mode=0o700, exist_ok=True)
            path = folder / f'{time.time_ns():020d}-{uuid.uuid4().hex[:8]}'
            fd = os.open(path.with_suffix('.tmp'), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            with os.fdopen(fd, 'wb') as out:
                out.write(self.store.sealer.seal_bytes(data) if self.store.sealer else data)
            os.replace(path.with_suffix('.tmp'), path)
            entry.path = path
        except OSError as error:
            LOG.warning('press note error=%s', type(error).__name__)

    def _forget_note(self, entry):
        """Its end is known. One the service's stop cut off keeps its note for the next start."""
        if entry.path and not (isinstance(entry.error, sqlite3.OperationalError) and self.stop.is_set()):
            entry.path.unlink(missing_ok=True)

    def presses_resume(self):
        """At the start: what was pressed and not carried out when the service stopped, in order."""
        try:
            notes = sorted(self._press_dir().iterdir())
        except OSError:
            return
        for path in notes:
            try:
                data = path.read_bytes()
                kept = json.loads(self.store.sealer.open_bytes(data) if self.store.sealer else data)
                # the time the disk took the file as it is (ctime) is the one thing a copy or a restore can't carry along
                if path.suffix or time.time() - kept['at'] > KEEP_NOTES or path.stat().st_ctime - kept['at'] > COPIED_SECONDS:
                    raise ValueError
            except (OSError, ValueError, KeyError, TypeError) as error:
                LOG.warning('press note dropped error=%s', type(error).__name__)
                path.unlink(missing_ok=True)
                continue
            entry = Press(kept['args'], kept.get('agent'), path)
            entry.answered = True
            self._queue_press(entry)

    def presses_shown(self, status):
        """The status with the presses still going in shown as pressed, and the ones refused after their answer."""
        kept = self._presses()
        with kept['lock']:
            waiting = [e.args for e in kept['waiting'] if e.args.get('choice') in SHOWN]
            failed = list(kept['failed'])
        if failed:
            status['press_failed'] = failed
        if waiting and status.get('suggestions'):
            pressed = {a.get('suggestion_id'): a for a in waiting}
            status['suggestions'] = [self._as_pressed(s, pressed[s['id']]) if s.get('id') in pressed else s for s in status['suggestions']]

    @staticmethod
    def _as_pressed(row, args):
        shown = {**row, 'status': SHOWN[args['choice']]}
        if args['choice'] == 'snooze':
            # its time as the page gave it; else a while from now, until the press is in and has worked it out
            shown['snoozed_until'] = args.get('snoozed_until') or (dt.datetime.fromisoformat(now()) + dt.timedelta(hours=1)).isoformat()
        elif args['choice'] != 'accept':
            shown['closed_at'] = row.get('closed_at') or now()
        return shown
