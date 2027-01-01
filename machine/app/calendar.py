"""The Calendar's actions, the App's part: a domain mixin of App (only assistant.py composes it; docs/code-map.md).

New event and edit (calendar_write), a meeting's notes (meeting_notes) and Try again on The Machine's own notes (meeting_notes_write). The
methods they call (calendar_write, meeting_notes, meeting_write and its worker) stay in assistant.py for now: they use
the hours, model and source helpers (now, local_tz, has_model, gog_read, ...), which move out of assistant.py first.

Where the Calendar starts (calendar_starts): a calendar's first read goes CALENDAR_BACK_DAYS back from when it was
connected (assistant.sync_calendar). Later reads roll on, and what came in stays, so nothing before that day is there.
Once every calendar's history is in (machine/app/history.py, a year back by default), the Calendar starts where that
history does.

Past what is read (30 days ahead), days are read live when someone looks (calendar_ahead, machine/sources/calendar_ahead.py). What The
Machine itself adds or changes is kept at once, however far ahead (calendar_keep)."""
import datetime as dt
import logging
import sqlite3
import threading

from machine import names as machine_names
from machine.graph import core as graph
from machine.meetings import calendar_busy, conversations
from machine.sending import calendar_writes
from machine.sources import calendar_ahead as ahead, live_lookup
from machine.sources.exclusions import calendar_title_excluded, routine_rules
from machine.sources.reading import CALENDAR_SERVICES, credential, gog_read
from machine.store import history

from timeutil import local_tz, now
from machine.sources.calendar import (
    CALENDAR_BACK_DAYS, calendar_account_owner, calendar_event,
)
from machine.owner_error import OwnerError

LOG = logging.getLogger('personal-assistant')
MODEL_WAIT = 12  # seconds a model waits for days that are read live
PAGE_WAIT = 2.5  # the Calendar for one answer; it asks again while they are being read
KEEP_WAIT = 5    # and a change for its event to be kept here; it goes on after that

CALENDARS = ('calendar', 'outlook_calendar', 'icloud_calendar', 'caldav', 'proton_calendar', 'ics', 'exchange')  # assistant.CALENDAR_SERVICES


def _when(value):
    """An ISO time or a bare (UTC) day as an aware datetime, None when it is neither."""
    try:
        at = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    except ValueError:
        return None
    return at if at.tzinfo else at.replace(tzinfo=dt.timezone.utc)


class CalendarApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {
        'calendar_write': 'calendar_write_action',
        'conversation_delete': 'conversation_delete_action',
        'meeting_notes': 'meeting_notes_action',
        'meeting_notes_write': 'meeting_notes_write_action',
    }

    def calendar_write_action(self, name, args, owner_dashboard):
        # the Calendar's New event and edit form: the owner's own tap, from the dashboard only
        if not owner_dashboard:
            raise OwnerError('Calendar changes come from your tap in the dashboard')
        return self.calendar_write(args)

    def conversation_delete_action(self, name, args, owner_dashboard):
        # Delete under a conversation's notes, in the dashboard (dashboard/calendar-conversations.js)
        if not owner_dashboard:
            raise OwnerError('Only the owner deletes a conversation, in the dashboard')
        return self.conversation_delete(args)

    def meeting_notes_action(self, name, args, owner_dashboard):
        return self.meeting_notes(args, owner_dashboard)

    def meeting_notes_write_action(self, name, args, owner_dashboard):
        # Try again on a meeting in the Calendar whose notes The Machine couldn't write (machine/briefings/writer.py)
        if not owner_dashboard:
            raise OwnerError('Only the owner asks for notes to be written, in the Calendar')
        return self.meeting_write(args)

    def calendar_ends(self, only=None):
        """The day (the owner's, ISO) the calendars stop being read (30 days ahead, sources/calendar.py): from then on an empty day
        may hold events that didn't come in yet. None while no calendar is known. only: of these calendar ids."""
        with self.store.connect() as db:
            until = calendar_busy.reach(db, self.config, dt.datetime.fromisoformat(now()), only)
        return until.astimezone(local_tz()).date().isoformat() if until else None

    def calendar_past_end(self, first, days, only=None, found=None, named=False):
        """{'not_read': a sentence for a model} when some of these days lie past what is read of the calendars, else {}. found: what was
        read of them just now (calendar_ahead). named: with which calendar it is, for the owner."""
        ends = self.calendar_ends(only)
        if not ends or (first + dt.timedelta(days=days - 1)).isoformat() < ends:
            return {}
        if found and found.needed and not found.missed and not found.reading:
            return {}
        names = self.calendar_names(found.missed) if named and found else []
        return {'not_read': f"{', '.join(names) or 'The calendar'} {'could only be' if names else 'is'} read up to {ends}. "
                            'That day and later ones can hold events that are not listed here: never call them free or empty.'}

    def calendar_names(self, accounts):
        """The owner's names for these calendars, as on Connections."""
        return list(dict.fromkeys(machine_names.card_title(a, self.config.get('accounts') or []) for a in accounts))

    def calendar_ahead(self, start, end, only=None, wait=MODEL_WAIT, **how):
        """What the calendars have between two moments past the days they are read in, read from them now (calendar_ahead.Found). only: of
        these calendar ids. Nothing is asked for days that are read anyway."""
        accounts = [a for a in live_lookup.readable(self.config, CALENDAR_SERVICES) if only is None or a['id'] in only]
        current = dt.datetime.fromisoformat(now())
        with self.store.connect() as db:
            wanted = [(a, routine_rules((getattr(self.store, 'exclusions', None) or {}).get(a['id']))[0], ahead.boundary(db, a['id'], current)) for a in accounts]
        found = self.calendar_reader().ask(wanted, start, end, wait=wait, **how)
        if found.rows:
            with self.store.connect() as db:
                if graph.anyone_forgotten(db):
                    found.rows = [r for r in found.rows if not self.store.left_out(db, r['account_id'], {**r, 'body': ''})]
        return found

    def calendar_reader(self):
        return self.__dict__.setdefault('_calendar_reader', ahead.Ahead(
            lambda account, start, end: ahead.window(self.config, account, start, end, pages=ahead.PAGES * len(ahead.blocks(start, end)),
                                                     rules=routine_rules((getattr(self.store, 'exclusions', None) or {}).get(account['id']))[0]),
            lambda account: any(a is account for a in self.config.get('accounts') or ())))

    def calendar_day_known(self, start, end, found):
        """Whether everything on the owner's own calendars between these moments is known: collected, or read just now (found)."""
        current, own = dt.datetime.fromisoformat(now()), calendar_busy.calendars(self.config)
        with self.store.connect() as db:
            spans = {i: calendar_busy.known(db, i, current) for i in own}
        return bool(own) and all(span and span[0] <= start and (span[1] >= end or i in found.whole) for i, span in spans.items())

    def calendar_keep(self, account_id, google_id, gone=False, transport=None):
        """An event The Machine just added, changed or took off (gone) is so in the Calendar right away, whatever day it is on: read back
        from its calendar and kept as a sync would. The syncs after it leave one past their days alone. Never in the way of the change."""
        account = next((a for a in self.config.get('accounts') or [] if a.get('id') == account_id), None)
        if not account:
            return
        done = threading.Event()

        def keep():
            try:
                with self.account_fence(account) as live:  # a sync under way finishes first, or it would take the event for one that left
                    if live:
                        self.calendar_store(account, google_id, gone, transport or calendar_writes.CalendarTransport(self.config, credential, gog_read))
            except Exception as error:  # noqa: BLE001 - the change is made; the next read brings it
                LOG.warning('calendar change not kept account=%s error=%s', account_id, type(error).__name__)
            finally:
                done.set()
        threading.Thread(target=keep, name='calendar-keep', daemon=True).start()
        done.wait(KEEP_WAIT)
        self.sync_soon(account_id)

    def calendar_store(self, account, google_id, gone, transport):
        raw = None if gone else transport.event(account, google_id)
        if raw and raw.get('status') != 'cancelled':
            if calendar_title_excluded(account, raw.get('summary')):
                return
            event = calendar_event(account, raw, transport.get(account, 'calendars.get', {}).get('timeZone') or str(local_tz()))
        else:
            event = self.store.tombstone(account['id'], google_id)
            if event:
                event['metadata']['status'] = 'cancelled'
        self.calendar_take(account, google_id, event)

    def calendar_take(self, account, source_id, event):
        """One event of a calendar into what is stored and what was read ahead. A review sees it once, as one a sync brings."""
        self.calendar_reader().put(account['id'], source_id, event if event and not event['deleted'] else None)
        if event:
            self.store.commit_page(account['id'], None, [event], record_sync=False)

    def calendar_stored(self, number):
        """The stored id of an event that was read ahead (its id then: calendar_ahead.FIRST_ID on), to change it or add notes to it. Any
        other id as it is."""
        value = calendar_writes.event_number(number)
        shown = self.calendar_reader().event(value) if ahead.is_ahead(value) else None
        if not shown:
            return number
        account, event = shown
        with self.account_fence(account) as live:
            if live:
                # without its description, so no review until a sync brings it whole
                self.calendar_take(account, event['source_id'], {**event, 'body': '', 'deleted': False, 'reviewed': True})
        with self.store.connect() as db:
            row = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account['id'], event['source_id'])).fetchone()
        return row['id'] if row else number

    def calendar_steps_stored(self, steps):
        """A next action, or a list of them, with the stored id of each event it changes."""
        if isinstance(steps, list):
            return [self.calendar_steps_stored(s) for s in steps]
        return {**steps, 'event': self.calendar_stored(steps['event'])} if isinstance(steps, dict) and steps.get('kind') == 'calendar' and steps.get('event') else steps

    def calendar_window(self, args, writable, owner):
        """The Calendar tab's meetings between args' from and to, and how it stands with the days past what is read: `ahead` {'done', 'reading',
        'missed': the calendars' names, 'read': the ids of those read just now}, None when they are all read anyway. live: read those now, else what is there already."""
        accounts, live = self.config['accounts'], bool(args.get('live'))
        start, end = (calendar_busy.moment(args.get(k)) for k in ('from', 'to'))
        found = None
        if start and end and dt.timedelta(0) < end - start <= dt.timedelta(days=43):
            found = self.calendar_ahead(start, end, wait=PAGE_WAIT if live else 0, page=live, look=not live, again=args.get('live') == 'again')
        meetings = self.store.calendar([a['id'] for a in accounts], args.get('from', ''), args.get('to', ''), owner, {c['id'] for c in writable},
                                       {a['id']: n for a in accounts if (n := calendar_account_owner(a))}, found)
        return meetings, {'done': found.done, 'reading': found.reading, 'missed': self.calendar_names(found.missed),
                          'read': list(found.whole)} if found and found.needed else None

    def calendar_conversations(self, start, end):
        """The recordings that are on no meeting, in the Calendar's window (machine/meetings/conversations.py): apart from its
        meetings, so nothing counts them. Only for the owner's dashboard."""
        start, end = calendar_busy.moment(start), calendar_busy.moment(end)
        if not start or not end:
            return []
        with self.store.connect() as db:
            return conversations.listed(db, *(at.astimezone(dt.timezone.utc).isoformat() for at in (start, end)))

    def conversation_delete(self, args):
        """A conversation's notes and transcript go together, as a message deleted at its source does (Store.commit_page):
        their words, and what quoted them."""
        event_id = args.get('event_id')
        with self.store.connect() as db:
            halves = conversations.halves(db, event_id) if type(event_id) is int else None
        if not halves:
            raise OwnerError('That conversation is not there anymore')
        account = next(iter(halves.values()))['account_id']
        gone = [self.store.tombstone(account, half['source_id']) for half in halves.values()]
        self.store.commit_page(account, None, [{**event, 'reviewed': True} for event in gone if event], record_sync=False)
        if getattr(self, 'graph_dirty', None):
            self.graph_dirty.set()
        return {'deleted': [half['id'] for half in halves.values()]}

    def calendar_meeting(self, number, writable, owner):
        """One meeting as the Calendar shows it, also one that was read ahead."""
        accounts = self.config['accounts']
        about = [a['id'] for a in accounts], owner, {c['id'] for c in writable}, {a['id']: n for a in accounts if (n := calendar_account_owner(a))}
        shown = self.calendar_reader().event(number) if ahead.is_ahead(number) else None
        if not shown:
            return self.store.meeting(about[0], number, *about[1:])
        start = calendar_busy.moment(shown[1]['occurred_at'])
        found = self.calendar_ahead(start, start + dt.timedelta(seconds=1), look=True, wait=0)
        return next((r for r in self.store.calendar(about[0], start.isoformat(), (start + dt.timedelta(seconds=1)).isoformat(), *about[1:], found) if r['id'] == number), None)

    def calendar_starts(self):
        """The first day the Calendar has meetings for: {'day': its local date, 'joined': True when that calendar came
        with the Machine's start, so the day is a week before the owner joined}. From the first successful read of the
        earliest connected calendar (sync history, kept as daily counts after 30 days). None before any calendar read."""
        ids = [a['id'] for a in self.config.get('accounts') or [] if a.get('service') in CALENDARS]
        if not ids:
            return None
        marks = ','.join('?' for _ in ids)
        reads = [f"SELECT MIN(at) FROM sync_activity WHERE status='success' AND account_id IN ({marks})",
                 f'SELECT MIN(day) FROM sync_daily WHERE syncs>failed AND account_id IN ({marks})']
        found = []
        with self.store.connect() as db:
            older, coming = history.calendar_start(db, ids), history.calendar_coming(db, ids)
            for read in reads:
                try:
                    found.append(db.execute(read, ids).fetchone()[0])
                except sqlite3.OperationalError:  # no daily counts yet
                    pass
        first = min((w for w in map(_when, filter(None, found)) if w), default=None)
        if not first or coming:  # no edge while older meetings still come in: they land before it
            return None
        started = _when(self.started_at() or '')
        day = (first - dt.timedelta(days=CALENDAR_BACK_DAYS)).astimezone(local_tz()).date().isoformat()
        if older and older < day:  # its history reaches further back
            return {'day': older, 'joined': False, 'history': True}
        return {'day': (first - dt.timedelta(days=CALENDAR_BACK_DAYS)).astimezone(local_tz()).date().isoformat(),
                'joined': bool(started and abs(first - started) <= dt.timedelta(days=2))}
