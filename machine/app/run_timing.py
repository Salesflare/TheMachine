"""Where a Do it run's time went, one line in the service log as it ends (docs/operations.md, "Preparation run timing"):
the wait after the press, the start, the first word from the model, its turns, the tools, the save. Seconds, counts and
the model's name only: never a text, a title or a tool's arguments.

What the database has (the press, the start, the save, the calls, the tokens) is read when the run ends. The model's own
times come from the bridge's model_call_ended hook (preparation_model_call), kept in memory only, so a turn costs no
write; an older bridge sends none and they show as "-"."""
import datetime as dt
import sqlite3
import threading
import time

import chat_model
from machine import fast_paths, speed_days
from machine.config import LOG
from machine.store import open_drafts

KEPT = 100  # runs with times in memory: far more than run at once
TURNS = {'owner': 'reply', 'ahead': 'ahead', 'opened': 'opened'}  # the one-turn reply, by who asked (fast_paths.PATHS)


def _at(text):
    return dt.datetime.fromisoformat(text).timestamp() if text else None


def _gap(start, end):
    return f'{max(0.0, end - start):.1f}s' if start and end else '-'


def _word(value):
    """A name from the runner or config as one plain word."""
    value = str(value or '')
    return value if value and all(c.isalnum() or c in '._:/-' for c in value) else 'unknown'


class RunTimingApp:
    ACTIONS = {'preparation_model_call': 'preparation_model_call_action'}

    def _timed(self, job_id):
        lock = self.__dict__.setdefault('_run_timing_lock', threading.Lock())
        with lock:
            kept = self.__dict__.setdefault('_run_timing', {})
            if job_id not in kept and len(kept) >= KEPT:
                kept.pop(next(iter(kept)))
            return kept.setdefault(job_id, {'turns': 0, 'model': 0.0, 'failed': 0})

    def model_asked(self, job_id):
        """The app itself asks the model now, for this to-do's run (one_turn.py, one_turn_change.py)."""
        self._timed(job_id).setdefault('asked', time.time())

    def run_admitted(self, job_id, build, runner, spans=None):
        self.__dict__.get('_run_told', {}).pop(job_id, None)
        self._timed(job_id).update(admitted=time.time(), build=build, runner=runner, spans=spans or {})

    def preparation_model_call_action(self, name, args, owner_dashboard=False):
        """One model call of a to-do's run ended (the bridge): how long it took and when its first byte came."""
        took, first = args.get('duration_ms'), args.get('first_byte_ms')
        if not isinstance(args.get('job_id'), str) or not isinstance(took, (int, float)) or isinstance(took, bool) or not 0 <= took < 3.6e6:
            return {'kept': False}
        times = self._timed(args['job_id'])
        times.setdefault('asked', time.time() - took / 1000)  # when the run's first model call began
        times['turns'] += 1
        times['model'] += took / 1000
        times['failed'] += args.get('ok') is False
        if 'first' not in times and isinstance(first, (int, float)) and not isinstance(first, bool) and 0 <= first <= took:
            times['first'] = time.time() - (took - first) / 1000
        return {'kept': True}

    def run_timed(self, job_id, status):
        """The run ended: its line. Never raises into the run."""
        try:
            told = self.__dict__.setdefault('_run_told', {})  # an ended run may be looked at again and again: one line
            if job_id in told:
                return
            if len(told) >= KEPT:
                told.pop(next(iter(told)), None)
            told[job_id] = True
            times = self.__dict__.get('_run_timing', {}).pop(job_id, {})
            with self.store.connect() as db:
                run = db.execute('SELECT r.started_at,r.saved_at,r.finished_at,p.decision_id,s.early FROM preparation_runs r '
                                 'JOIN suggestions s ON s.id=r.suggestion_id LEFT JOIN preparations p ON p.job_id=r.job_id WHERE r.job_id=?', (job_id,)).fetchone()
                if not run:
                    return
                decision = db.execute('SELECT created_at,source FROM decisions WHERE id=?', (run['decision_id'],)).fetchone() if run['decision_id'] else None
                calls = db.execute('SELECT started_at,finished_at,error FROM preparation_calls WHERE job_id=? ORDER BY started_at', (job_id,)).fetchall()
                attempt = db.execute('SELECT count(*) tries,max(provider) provider,max(model) model,max(asked_effort) asked,max(effort) effort,'
                                     'sum(tokens_in) tokens_in,sum(tokens_out) tokens_out FROM run_attempts WHERE run_id=?', (job_id,)).fetchone()
            begun, saved, ended = _at(run['started_at']), _at(run['saved_at']), _at(run['finished_at']) or time.time()
            owner = decision and decision['source'] in ('dashboard', 'telegram') and decision['created_at'] <= run['started_at']  # not one said while it worked
            effort = attempt['effort'] if attempt['effort'] not in (None, 'unknown') else attempt['asked'] if attempt['asked'] not in (None, 'default') else \
                chat_model.main(self.config)[1]
            tools = sum(max(0.0, _at(c['finished_at']) - _at(c['started_at'])) for c in calls if c['finished_at'])
            known = bool(times.get('turns'))
            if times.get('build') is not None:
                speed_days.start(times['build'], times.get('spans') or {})
            if calls and begun:
                speed_days.note('first_call', max(0.0, _at(calls[0]['started_at']) - begun))
            asked = 'owner' if owner else 'opened' if open_drafts.mine(run['decision_id']) else 'ahead' if run['early'] else 'other'
            self.path_noted(times, asked, saved - begun if saved and begun else None)
            LOG.info('preparation run timing job=%s path=%s one_turn=%s why=%s asked=%s status=%s press_to_model=%s queue=%s build=%s runner=%s first_byte=%s first_call=%s saved=%s ended=%s '
                     'turns=%s model_time=%s failed_turns=%s calls=%s tool_time=%.1fs failed_calls=%s tries=%s model=%s effort=%s tokens_in=%s tokens_out=%s',
                     _word(job_id), times.get('path', 'full'), f"{times['one_turn']:.1f}s" if 'one_turn' in times else '-', _word(times.get('why') or '-'), asked, _word(status),
                     _gap(_at(decision['created_at']), times.get('asked')) if owner else '-',
                     _gap(_at(decision['created_at']), begun) if owner else '-',
                     f"{times['build']:.1f}s" if 'build' in times else '-', f"{times['runner']:.1f}s" if 'runner' in times else '-',
                     _gap(begun, times.get('first')), _gap(begun, _at(calls[0]['started_at']) if calls else None), _gap(begun, saved), _gap(begun, ended),
                     times['turns'] if known else '-', f"{times['model']:.1f}s" if known else '-', times['failed'] if known else '-',
                     len(calls), tools, sum(bool(c['error']) for c in calls), attempt['tries'],
                     _word(f"{attempt['provider']}/{attempt['model']}"), _word(effort), attempt['tokens_in'] or '-', attempt['tokens_out'] or '-')
        except (sqlite3.Error, ValueError, KeyError, TypeError) as error:
            LOG.warning('preparation run timing error=%s', type(error).__name__)

    def path_noted(self, times, asked, saved=None):
        """This draft in the day's counts of the quick ways (fast_paths.py). times: the run's, as kept while it went."""
        why, tried, path = times.get('why'), times.get('tried'), TURNS.get(asked, 'other')
        if times.get('path') == 'one_turn':
            fast_paths.note('change' if tried == 'change' else path, fast_paths.WORKED, times.get('one_turn') or 0.0)
        elif tried:
            fast_paths.note('change' if tried == 'change' else path, why or 'failed', times.get('tried_for') or 0.0)
        elif why and why != 'off':
            fast_paths.note(path, fast_paths.NOT_ASKED + why)
        if times.get('path') != 'one_turn' and saved is not None:
            fast_paths.note('full', fast_paths.WORKED, saved)
