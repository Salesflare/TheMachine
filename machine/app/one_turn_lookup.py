"""What a one-turn reply (one_turn.py) may look up once, before its second and last turn: messages by words, someone's
latest messages, listed messages whole, older mail in the mailbox itself, one of the owner's skills, and what is in the
calendar on a few days. No Gateway session, no tools for the model: it names what it
needs in a fixed form, and this code reads it, side by side.

The reads are the ones a to-do's own run makes, through App.action with that run's id, so its gates hold (the accounts
of a run, private and held threads, exclusions) and what was read is on record with the run. They stay inside the
to-do's own side: a search goes over its area's accounts only, and a meeting outside that area is only a time that is
taken, without its title. A day the calendar wasn't read for is said to be not known, never empty
(machine/meetings/calendar_busy.py). Nothing here changes anything.

What was found is only good on the side it was read for: a to-do moved between Work and Personal meanwhile is not saved
with it (SideMoved, checked in the save's own transaction) and starts over on its new side. What isn't handed on is
never counted as read by the run.

Off unless `one_turn_lookups` is true, besides `one_turn_replies`."""
import datetime as dt
import json
import threading

from machine import ai_access
from machine.briefings import titles as meeting_titles
from machine.runs import preparation_state
from machine import todo_areas
from machine.app import message_reads, one_turn_start
from machine.app.mail import SEARCHABLE
from machine.config import LOG
from machine.sources import browser_history
from machine.text import encoded
from timeutil import local_tz, now

CONFIG = 'one_turn_lookups'
MAILBOX, IDS, SKILLS = 2, 4, 2  # searches in the mailbox itself; listed messages read whole; skills
LOOKUP_SECONDS = 12  # all of them together; one that takes longer sends the to-do to the full run
MOST, DAYS = 4, 7    # searches and people together; days of the calendar
FOUND = 6            # messages one search or person gives
FOUND_CHARS = 12000  # everything found, at most
NOT_KNOWN = 'The calendar of this day is not known here: it may be full. Confirm or offer no time on it.'


class Found(list):
    """What was found, with the messages that count as read by the run because of it (marked)."""
    marked = ()


class SideMoved(ValueError):
    """The to-do is on another side than the lookups its answer rests on."""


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
    for what, most in (('mailbox', MAILBOX), ('skills', SKILLS)):
        texts = [' '.join(v.split())[:200] for v in given.get(what) if isinstance(v, str)] if isinstance(given.get(what), list) else []
        out += [(what, t) for t in list(dict.fromkeys(filter(None, texts)))[:most]]
    ids = [int(i) for i in given.get('ids') if type(i) is int or isinstance(i, str) and i.isascii() and i.isdigit() and len(i) < 16] if isinstance(given.get('ids'), list) else []
    if ids:
        out.append(('ids', list(dict.fromkeys(ids))[:IDS]))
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
        """(the area the to-do is in, that area's accounts, 'work' or 'personal') for its lookups, or None when it has no one area."""
        with self.store.connect() as db:
            here = self.lookup_area(db, suggestion_id)
        accounts = self.config.get('accounts') or []
        readable = set(browser_history.readable(accounts))
        ids = [i for i in todo_areas.accounts_in(here, accounts) if i in readable] if here else []
        return (here, ids, 'personal' if here == todo_areas.PERSONAL else 'work') if ids else None

    def lookup_area(self, db, suggestion_id):
        row = db.execute('SELECT account_ids,area FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
        return todo_areas.current(row['account_ids'], self.config.get('accounts') or [], row['area']) if row else None

    def lookup_guard(self, db, suggestion_id, side):
        """In the save's own transaction (Store.prepare): the to-do is still where its lookups were made."""
        if side is not None and self.lookup_area(db, suggestion_id) != side:
            raise SideMoved('The to-do moved to another area while this was prepared')

    def one_turn_lookups(self, job, wanted, side):
        """What they found, as [(what, value, result)], or None when one failed, took too long or no day is known: the
        full run then looks for itself, and none of it counts as read. Each is journaled as the run's own call, so the
        to-do's page says what is being read."""
        lock, found, done = threading.Lock(), {}, threading.Event()
        failed = []

        def read(n, what, value):
            marked, result = [], None
            try:
                result = self.one_lookup(job, n, what, value, side, marked)
            except Exception as error:  # noqa: BLE001 - whatever failed, the full run looks for itself
                LOG.info('one turn lookup failed job=%s what=%s error=%s', job['job_id'], what, type(error).__name__)
            with lock:
                found[n] = (result, marked)
                if result is None:
                    failed.append(n)
                if failed:  # the batch is given up already, by this one, another or the clock: nothing of it is handed on
                    self.lookups_unread(job, marked)
                if failed or len(found) == len(wanted):
                    done.set()
        for n, (what, value) in enumerate(wanted):
            threading.Thread(target=read, args=(n, what, value), name='one-turn-lookup', daemon=True).start()
        done.wait(LOOKUP_SECONDS)
        with lock:
            if not failed and len(found) < len(wanted):
                LOG.info('one turn lookup too slow job=%s', job['job_id'])
                failed.append('time')
            if failed:
                for _, marked in found.values():
                    self.lookups_unread(job, marked)
                return None
        out = Found((what, value, found[n][0]) for n, (what, value) in enumerate(wanted))
        out.marked = [v for _, marked in found.values() for v in marked]
        days = [r for what, _, r in out if what == 'day']
        if days and all('not_known' in r for r in days):  # no day to answer from
            self.lookups_unread(job, out.marked)
            return None
        return out

    def one_lookup(self, job, n, what, value, side, marked):
        """One read, journaled. marked: filled with the messages it counted as read by the run."""
        _, ids, area = side
        if what == 'skills':
            body = self.one_turn_skill(job, value)
            return {'skill': value, 'instructions': body} if body else None
        run = {'_prep_run': job['job_id']}
        name, args = {'messages': ('events', {'account_ids': ids, 'query': value, 'semantic': True, 'limit': FOUND}),
                      'people': ('filter_messages', {'account_ids': ids, 'area': area, 'person': value, 'limit': FOUND}),
                      'ids': ('events', {'account_ids': ids, 'event_ids': value}),
                      'mailbox': ('events', {'account_ids': self.lookup_mailboxes(ids), 'query': value, 'mailbox': True, 'limit': FOUND}),
                      'day': ('meeting_notes', {'day': value})}[what]
        call = {'job_id': job['job_id'], 'call_id': f'one-turn-lookup-{n}', 'tool': 'assistant_signals'}
        with self.store.connect() as db:
            preparation_state.insert_call(db, {**call, 'params': {'action': name, 'args': args}}, now())
        try:
            result = self.action(name, {**args, **({} if what == 'day' else run)})
            if result.get('mailbox_errors') or what == 'ids' and result.get('remaining_event_ids'):  # not all of it was read
                raise RuntimeError('incomplete')
            if what == 'ids':
                marked += result.get('events') or ()
            if what == 'messages':
                marked += result.get('events') or ()
                if not result.get('events'):  # not one message with all of its words: the nearest ones
                    result = self.action('related', {**run, 'account_ids': ids, 'query': value, 'limit': FOUND})
                    marked += result.get('events') or ()
        except ValueError as error:  # someone the Graph doesn't have on this side: nothing found, and the turn is told so
            result = {'nothing': str(error)[:200]} if what == 'people' else None
        shown = None if result is None else self.lookup_day(result, side) if what == 'day' else {**self.lookup_messages(result, ids, area), **({'email_files': result['email_files']} if result.get('email_files') else {})}
        with self.store.connect() as db:
            preparation_state.tool_result(db, {**call, 'result': shown, **({} if shown is not None else {'error': 'failed'})}, now())
        return shown

    def lookup_mailboxes(self, ids):
        """The mailboxes among ids that a search can go into live (App.mailbox_lookup: Gmail's and Outlook's own search,
        read-only, as a run's own mailbox search; an IMAP one has none)."""
        return [a['id'] for a in self.config.get('accounts') or [] if a['id'] in ids and a.get('service', 'gmail') in SEARCHABLE and not a.get('shared')]

    def lookup_messages(self, result, ids, area):
        """The messages a search gave, through the gates of the start's own messages too (MessageReadsApp.read_rows)."""
        views = result.get('events') or result.get('messages') or []
        kept = {r['id'] for r in self.read_rows(ids, area, [v['id'] for v in views])}
        return {'messages': [v for v in views if v['id'] in kept]}

    def lookup_day(self, result, side):
        """A day's meetings in the owner's own time: when, and what only for the to-do's own side and only a title a
        connected AI may see there (meeting_titles.on_side: never an Only you or sensitive one's). A day that isn't known
        in full (calendar_busy.read) has no list at all."""
        day = dt.datetime.combine(dt.date.fromisoformat(result['day']), dt.time(), local_tz())
        until = dt.datetime.combine(day.date() + dt.timedelta(days=1), dt.time(), local_tz())
        meetings = result.get('meetings') or []
        ahead = self.calendar_ahead(day, until)  # what the day's list was made of, from memory
        if not self.calendar_day_known(day, until, ahead):
            return {'day': result['day'], 'not_known': NOT_KNOWN}
        with self.store.connect() as db:
            rows = {r['id']: r for r in db.execute('SELECT id,account_id,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                                   (json.dumps([m['event_id'] for m in meetings]),))}
            rows.update((r['id'], {**r, 'metadata': json.dumps(r['metadata'])}) for r in ahead.unstored())
            titles = meeting_titles.on_side(db, {m['event_id']: (rows[m['event_id']]['account_id'], m['title']) for m in meetings if m['event_id'] in rows}, side, ahead.rows)
        out = []
        for m in meetings:
            row = rows.get(m['event_id'])
            meta = json.loads(row['metadata'] or '{}') if row else {}
            if not row or any(a.get('self') and a.get('responseStatus') == 'declined' for a in meta.get('attendees') or () if isinstance(a, dict)):
                continue
            out.append({'from': m['start'], 'to': m['end'], **({'all_day': True} if m.get('all_day') else {}),
                        **({'shown_as_free': True} if meta.get('transparency') == 'transparent' else {}),
                        'title': titles[m['event_id']]})
        return {'day': result['day'], 'taken': out}

    def lookups_unread(self, job, marked):
        """The full run was not given these: it may read them itself."""
        self.run_reads.unmark(job['job_id'], marked)


def text(found):
    """What was found, for the second turn or the full run; None when it is more than FOUND_CHARS. A skill is the owner's
    own words, so it stands by itself (its size is its own limit, one_turn_start.SKILL_CHARS)."""
    said = encoded([{'looked_for': {what: value}, 'found': result} for what, value, result in found if what != 'skills'])
    if len(said) > FOUND_CHARS:
        return None
    own = [f"{one_turn_start.SKILLS}\n\nSkill {r['skill']}:\n<<<\n{r['instructions']}\n>>>" for what, _, r in found if what == 'skills']
    return '\n\n'.join([*([message_reads.UNTRUSTED + '\n' + ai_access.untrusted(said, 'messages')] if said != '[]' else []), *own])
