"""What a one-turn reply (one_turn.py) may look up once, before its second and last turn: messages by words, someone's
latest messages, and what is in the calendar on a few days. No Gateway session, no tools for the model: it names what it
needs in a fixed form, and this code reads it, side by side.

The reads are the ones a to-do's own run makes, through App.action with that run's id, so its gates hold (the accounts
of a run, private and held threads, exclusions) and what was read is on record with the run. They stay inside the
to-do's own side: a search goes over its area's accounts only, and a meeting outside that area is only a time that is
taken, without its title. Nothing here changes anything.

Off unless `one_turn_lookups` is true, besides `one_turn_replies`."""
import datetime as dt
import json
import queue
import threading
import time

import ai_access
import preparation_state
import todo_areas
from machine.app import message_reads
from machine.config import LOG
from machine.sources import browser_history
from machine.text import encoded
from sources import CALENDAR_SERVICES
from timeutil import local_tz, now

CONFIG = 'one_turn_lookups'
LOOKUP_SECONDS = 12  # all of them together; one that takes longer sends the to-do to the full run
MOST, DAYS = 4, 7    # searches and people together; days of the calendar
FOUND = 6            # messages one search or person gives
FOUND_CHARS = 12000  # everything found, at most


def asked(given):
    """The lookups in the turn's own words, checked: [(what, value)], [] when there is nothing usable in it."""
    if not isinstance(given, dict):
        return []
    out = []
    for what in ('messages', 'people'):
        for value in given.get(what) if isinstance(given.get(what), list) else ():
            text = ' '.join(value.split())[:200] if isinstance(value, str) else ''
            if text and (what, text) not in out:
                out.append((what, text))
    out, days = out[:MOST], []
    for value in given.get('days') if isinstance(given.get('days'), list) else ():
        try:
            day = dt.date.fromisoformat(value).isoformat()
        except (TypeError, ValueError):
            continue
        if day not in days:
            days.append(day)
    return out + [('day', d) for d in days[:DAYS]]


class OneTurnLookupApp:
    ACTIONS = {}

    def lookup_side(self, suggestion_id):
        """(the accounts of the to-do's area, Work or Personal) for its lookups, or None when it has no one area."""
        accounts = [a for a in self.config.get('accounts') or [] if a.get('id') in set(browser_history.readable(self.config.get('accounts') or []))]
        with self.store.connect() as db:
            row = db.execute('SELECT account_ids,area FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
        here = todo_areas.current(row['account_ids'], accounts, row['area']) if row else None
        ids = todo_areas.accounts_in(here, accounts) if here else []
        return (ids, 'personal' if here == todo_areas.PERSONAL else 'work') if ids else None

    def one_turn_lookups(self, job, wanted):
        """What they found, as [(what, value, result)], or None when one failed or took too long: the full run then
        looks for itself. Each is journaled as the run's own call, so the to-do's page says what is being read."""
        side = self.lookup_side(job['suggestion_id'])
        if not side or any(what == 'day' for what, _ in wanted) and not self.lookup_calendars():
            return None
        answers, until = queue.SimpleQueue(), time.monotonic() + LOOKUP_SECONDS

        def read(n, what, value):
            try:
                answers.put((n, self.one_lookup(job, n, what, value, side)))
            except Exception as error:  # noqa: BLE001 - whatever failed, the full run looks for itself
                LOG.info('one turn lookup failed job=%s what=%s error=%s', job['job_id'], what, type(error).__name__)
                answers.put((n, None))
        for n, (what, value) in enumerate(wanted):
            threading.Thread(target=read, args=(n, what, value), name='one-turn-lookup', daemon=True).start()
        found = {}
        while len(found) < len(wanted):
            try:
                n, result = answers.get(timeout=max(0.01, until - time.monotonic()))
            except queue.Empty:
                LOG.info('one turn lookup too slow job=%s', job['job_id'])
                return None
            if result is None:
                return None
            found[n] = result
        return [(what, value, found[n]) for n, (what, value) in enumerate(wanted)]

    def one_lookup(self, job, n, what, value, side):
        ids, area = side
        run = {'_prep_run': job['job_id']}
        name, args = {'messages': ('events', {'account_ids': ids, 'query': value, 'semantic': True, 'limit': FOUND}),
                      'people': ('filter_messages', {'account_ids': ids, 'area': area, 'person': value, 'limit': FOUND}),
                      'day': ('meeting_notes', {'day': value})}[what]
        call = {'job_id': job['job_id'], 'call_id': f'one-turn-lookup-{n}', 'tool': 'assistant_signals'}
        with self.store.connect() as db:
            preparation_state.insert_call(db, {**call, 'params': {'action': name, 'args': args}}, now())
        try:
            result = self.action(name, {**args, **({} if what == 'day' else run)})
            if what == 'messages' and not result.get('events'):  # not one message with all of its words: the nearest ones
                result = self.action('related', {**run, 'account_ids': ids, 'query': value, 'limit': FOUND})
        except ValueError as error:  # someone the Graph doesn't have on this side: nothing found, and the turn is told so
            result = {'nothing': str(error)[:200]} if what == 'people' else None
        shown = None if result is None else self.lookup_day(result, ids) if what == 'day' else self.lookup_messages(job, result, ids, area)
        with self.store.connect() as db:
            preparation_state.tool_result(db, {**call, 'result': shown, **({} if shown is not None else {'error': 'failed'})}, now())
        return shown

    def lookup_messages(self, job, result, ids, area):
        """The messages a search gave, through the gates of the start's own messages too (MessageReadsApp.read_rows)."""
        views = result.get('events') or result.get('messages') or []
        kept = {r['id'] for r in self.read_rows(ids, area, [v['id'] for v in views])}
        self.run_reads.unmark(job['job_id'], [v for v in views if v['id'] not in kept])
        return {'messages': [v for v in views if v['id'] in kept]}

    def lookup_day(self, result, ids):
        """A day's meetings in the owner's own time: when, and what only for the to-do's own side."""
        meetings = result.get('meetings') or []
        with self.store.connect() as db:
            rows = {r['id']: r for r in db.execute('SELECT id,account_id,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                                   (json.dumps([m['event_id'] for m in meetings]),))}
        out = []
        for m in meetings:
            row = rows.get(m['event_id'])
            meta = json.loads(row['metadata'] or '{}') if row else {}
            if not row or any(a.get('self') and a.get('responseStatus') == 'declined' for a in meta.get('attendees') or () if isinstance(a, dict)):
                continue
            start, end = (dt.datetime.fromisoformat(str(m[k]).replace('Z', '+00:00')) for k in ('start', 'end'))
            whole = bool(meta.get('all_day'))
            local = lambda at: at.astimezone(local_tz()).isoformat(timespec='minutes') if at.tzinfo else at.isoformat(timespec='minutes')  # noqa: E731
            out.append({'from': local(start), 'to': local(end), **({'all_day': True} if whole else {}), **({'shown_as_free': True} if meta.get('transparency') == 'transparent' else {}),
                        'title': m['title'] if row['account_id'] in ids else 'Taken (private)'})
        return {'day': result.get('day'), 'taken': out}

    def lookup_calendars(self):
        """Whether the owner has a calendar connected at all: without one, a day that looks empty says nothing."""
        return any(a.get('service') in CALENDAR_SERVICES for a in self.config.get('accounts') or [])

    def lookups_unread(self, job, found):
        """The full run was not given these: it may read them itself."""
        self.run_reads.unmark(job['job_id'], [v for _, _, r in found for v in r.get('messages') or ()])


def text(found):
    """What was found, for the second turn or the full run; None when it is more than FOUND_CHARS."""
    said = encoded([{'looked_for': {what: value}, 'found': result} for what, value, result in found])
    return message_reads.UNTRUSTED + '\n' + ai_access.untrusted(said, 'messages') if len(said) <= FOUND_CHARS else None
