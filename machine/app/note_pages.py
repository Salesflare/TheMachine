"""Trips and events, the App's part: a domain mixin of App (only machine/main.py composes it; docs/code-map.md).

Trips (machine/knowledge/trip_notes.py) and events (machine/knowledge/event_notes.py) come in from booking and ticket mail in plain code and show in
Calendar as bands (calendar_notes); a band opens its page (note_page, read through /api/graph), each line with the
message it came from. They are kept in machine/knowledge/note_pages.py's tables. The Notes feature that used those tables too is gone:
its notes stay in the database untouched (note_pages, note_page_lines, note_page_links and the tables listed under
"Notes in the Graph" in machine/export/coverage.py), and no code reads or writes them."""
import json
import logging
from datetime import date, timedelta
from email.utils import parseaddr
from time import monotonic, time

from i18n import t
import model_service
from models import included, job_model
from machine.app import page_kept
from machine.app import page_own
from machine.app import passkey_notice
from machine.experiments import questions
from machine.knowledge import event_notes
from machine.knowledge import living_pages
from machine.knowledge import note_pages
from machine.knowledge import page_look
from machine.knowledge import page_work
from machine.owner_error import OwnerError
from machine.store import ahead_budget, trip_line
from machine import feature_flags
from machine import todo_areas
from machine.knowledge import trip_notes
from timeutil import clock, local_tz, now, today

LOG = logging.getLogger('personal-assistant')
EVENTS_EVERY = 3600  # seconds: the events brought up to date without new ticket mail (a to-do made later)


def _sender(metadata, mine):
    """The name a message came from (its From's name, else its address), or '' when it has none or the owner sent it.
    metadata: as Store.events gives it (read already), or its JSON."""
    try:
        meta = metadata if isinstance(metadata, dict) else json.loads(metadata or '{}')
    except (TypeError, ValueError):
        return ''
    name, address = parseaddr(str(meta.get('from') or '') if isinstance(meta, dict) else '')
    if not address or address.casefold() in mine:
        return ''
    return ' '.join(name.strip('"\' ').split())[:80] or address[:80]


class NotesApp:
    ACTIONS = {'living_page': 'living_action', 'page_request': 'page_request_action', 'page_save': 'page_save_action', 'page_doing': 'page_doing_action',
               'page_look': 'page_look_action', 'page_work_out': 'page_work_out_action', 'page_hand_in': 'page_hand_in_action',
               'trip_line_hide': 'trip_line_hide_action'}

    def page_questions(self, db, account, brand):
        """(the questions a service asks AI, their days) of a brand, kept while experiments are on (machine/experiments/questions.py);
        None without. A page's numbers show them (machine/knowledge/page_figures.py)."""
        if not questions.on(self.config) or not questions.has(db):
            return None
        listed, readings = questions.of(db, account['id'], brand), questions.readings(db, account['id'], brand)
        return (listed, readings) if listed and readings else None

    def page_own(self, db, wanted=None):
        return page_own.connected(self, db, wanted)

    def page_planner(self):
        """(model, thinking) of what a new page shows, or None for the small model. It is made once for a request, and the small model got one in
        three wrong that the main one got right (evals/pages/plans.py), so: the owner's own main model, thinking a little. On Included AI, whose
        main model is the small one, the one its drafts run on, while the month has room for that (ahead_budget.better_room)."""
        if not included(self.config):
            return None, 'low'
        better = job_model(self.config, 'drafts')
        room = ahead_budget.better_room(getattr(self, 'included_budget_seen', (None, None))[1], time())
        return ('/'.join(better), 'off') if better and room else None  # it thinks a little whatever is asked

    def page_plan_ask(self, prompt, watch, timeout):
        """The planner's reply; the small model's when that one gives none in time."""
        given, small, start = self.__dict__.get('page_plan_model'), self.__dict__.get('routine_trigger_model'), monotonic()  # given, small: tests and evals
        planner = None if small and not given else self.page_planner()
        if given or planner:
            try:
                reply = given(prompt) if given else model_service.run(self.config, prompt, *planner, timeout=timeout, purpose='page_plan', asked=True)
                if reply:
                    return reply
            except Exception as error:  # noqa: BLE001 - the small model does it
                LOG.warning('page plan model error=%s', type(error).__name__)
            timeout -= monotonic() - start
        return self.routine_trigger_ask(prompt, watch, timeout=timeout) if timeout > 2 else ''

    def page_titles(self, blocks, ask):
        """The job titles not read before, when one of these blocks counts or picks people by position (machine/graph/positions.py)."""
        if any(page_kept.by_position(b) for b in blocks):
            page_kept.read_titles(self, ask)

    def page_boards(self, db):
        return page_own.board_names(db)

    def page_request_action(self, name, args, owner_dashboard):
        """assistant page-new: the to-do chat's agent read a request for a page in the owner's message, in any language.
        The page is private and only reads, so it is made at once, in the background."""
        if self.config.get('living_pages') is not True:
            raise OwnerError('Pages are off on this Machine.')
        request = ' '.join(str(args.get('request') or '').split())[:500]
        if not request:
            raise ValueError('Give --request: what the page should show, in the owner\'s words.')
        with self.store.connect() as db:  # kept with its sentence first: one that fails now is tried again (living_pages.tick)
            node = living_pages.new(db, wants={'say': request, 'why': 'working', 'service': None})
        self.routine_spawn(lambda key: living_pages.say(self, node, request, waited=True), 'page:' + node)
        return {'said': 'The page is being made and shows under Pages in a minute.'}

    def living_action(self, name, args, owner_dashboard):
        if not owner_dashboard or self.config.get('living_pages') is not True:
            raise OwnerError('Pages are off on this Machine.')
        return living_pages.act(self, args)

    def page_save_action(self, name, args, owner_dashboard=False):
        """A page's run hands over a table (machine/engine/tools/pages.py): in none of the sets of machine/actions.py, as only that run may."""
        return page_work.save(self, args)

    def page_doing_action(self, name, args, owner_dashboard=False):
        page_work.doing(self, args.get('_page_run'), args)

    def page_look_action(self, name, args, owner_dashboard=False):
        return page_look.look(self, args)

    def page_work_out_action(self, name, args, owner_dashboard=False):
        return page_look.work_out(self, args)

    def page_hand_in_action(self, name, args, owner_dashboard=False):
        return page_look.hand_in(self, args)

    def page_looker(self):
        """{provider, model, thinking} of the run that looks a new page up: as page_planner; {} is the model of any other work."""
        if given := self.__dict__.get('page_look_model'):  # evals
            return given
        model, thinking = self.page_planner() or (None, None)
        return {**(dict(zip(('provider', 'model'), model.split('/', 1))) if model else {}), **({'thinking': thinking} if thinking else {})}

    def for_a_page(self, rows, args):
        """The rows a page's own run may read (`_page_run`, set by the engine): what may be on a page, nothing else. Any other read as it was."""
        if not args.get('_page_run') or not rows:
            return rows
        with self.store.connect() as db:
            may = page_work.visible(self, db, [r['id'] for r in rows])
        return [r for r in rows if r['id'] in may]

    def page_ready(self, node):
        """A page is made, or as far as it got, and the owner isn't looking: the same quiet notice as other finished work."""
        with self.store.connect() as db:
            row = note_pages.living(db, note_pages.parse_id(node))
        if row:
            part = bool(json.loads(row['data'] or '{}').get('work'))
            passkey_notice.notice(self, 'page:' + node, row['title'] or t('New page'), t('Your page is partly ready.') if part else t('Your page is ready.'), fragment='#pages/' + node.partition(':')[2])

    def living_tick(self, key):
        living_pages.tick(self)

    def trip_notes_step(self):
        """Every ten minutes, plain code: new booking mail kept (trip_notes.collect), then the trips and events
        (machine/knowledge/event_notes.py) brought up to date when there was any. The events also once an hour without new mail, so a
        to-do made from a ticket mail later on opens from its line. Bookings the history worker found in mail held from
        before (HistoryApp.history_bookings) count as new mail, and so does the first round after a start. Returns the
        trips and events it changed."""
        try:
            accounts, clock = self.config.get('accounts') or [], monotonic()
            added = self.__dict__.pop('trip_bookings_added', False) or not getattr(self, 'trip_notes_built', False)
            with self.store.connect() as db:
                looked = trip_notes.look(db)  # up to 5,000 mails: no press or sync waits behind this for the write lock
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                kept = trip_notes.collect(db, looked) or added
                touched = []
                if kept:
                    found, keep = trip_notes.drafts(db, accounts)
                    touched = note_pages.sync(db, 'trip', found, now(), keep)
                if kept or clock - getattr(self, 'event_notes_at', -EVENTS_EVERY) >= EVENTS_EVERY:
                    self.event_notes_at = clock
                    found, keep = event_notes.drafts(db, accounts)
                    touched += note_pages.sync(db, 'event', found, now(), keep)
            self.trip_notes_built = True
            return touched
        except Exception as error:  # the next round tries again from the same mail
            LOG.warning('trip notes error=%s', type(error).__name__)
            if added:
                self.trip_bookings_added = True
            return []

    def calendar_notes(self, start, end):
        """The trips and events that touch the Calendar's window, as bands: a day either side, since the window's edges
        are instants and their dates are local days (the Calendar keeps what touches each week)."""
        try:
            first = (date.fromisoformat(start[:10]) - timedelta(days=1)).isoformat()
            last = (date.fromisoformat(end[:10]) + timedelta(days=1)).isoformat()
        except ValueError:
            return []
        with self.store.connect() as db:
            found = note_pages.dated(db, first, last)
        nights = (lambda x: trip_notes.nights_left(x['data'], today().isoformat())) if self.trip_line_on() else (lambda x: 0)
        return [{**{k: x[k] for k in ('id', 'kind', 'name', 'starts', 'ends')}, **({'nights': n} if (n := nights(x)) else {})} for x in found]

    def trip_line_on(self):
        return feature_flags.on(getattr(self, 'config', None), 'trip_line')

    def trip_line_view(self):
        """The trips the line above the to-dos is about (trip_notes.ahead): the status's `trips`."""
        if not self.trip_line_on():
            return []
        with self.store.connect() as db:
            return trip_notes.ahead(db, clock().astimezone(local_tz()))

    def trip_line_hide_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner hides a trip’s line, on the dashboard')
        node = note_pages.node_id(note_pages.parse_id((args or {}).get('id')))
        with self.store.connect() as db:
            trip_line.hide(db, node)
        return {'trips': self.trip_line_view()}

    def note_page(self, node):
        """A trip's or an event's page, opened from its band in Calendar: each line with the message it came from (what
        and when), so it opens from there. Any other kind is not found (ValueError, a 404)."""
        with self.store.connect() as db:
            found = note_pages.page(db, node)
            if self.trip_line_on() and found['kind'] == 'trip':
                found['no_stay'] = trip_notes.no_stay(found, today().isoformat())
                owed = trip_notes.refund_todos(db, {x['event_id'] for x in found['lines'] if x.get('event_id')})
                for x in found['lines']:  # a refund being chased opens from the first line of its booking
                    if todo := owed.pop(x.get('event_id'), None):
                        x['data'] = {**(x.get('data') or {}), 'todo': todo}
        todos = sorted({str(x['data']['todo']) for x in found['lines'] if isinstance(x.get('data'), dict) and x['data'].get('todo')})
        if todos:  # a ticket's line opens its to-do, while it is there
            with self.store.connect() as db:
                there = {r['id'] for r in db.execute("SELECT id FROM suggestions WHERE id IN (SELECT value FROM json_each(?))", (json.dumps(list(todos)),))}
            for x in found['lines']:
                todo = str((x.get('data') or {}).get('todo') or '')
                if todo in there:
                    x['todo'] = todo
        ids = sorted({x['event_id'] for x in found['lines'] if x.get('event_id')})
        if ids:
            rows = {r['id']: r for r in self.store.events([a['id'] for a in self.config['accounts']], event_ids=ids)}
            mine = {str(a.get('email') or '').casefold() for a in self.config['accounts']} - {''}
            for x in found['lines']:
                r = rows.get(x.get('event_id'))
                if r:
                    x['source'] = {'id': r['id'], 'kind': r['kind'], 'title': r['title'][:200], 'occurred_at': r['occurred_at']}
                    who = _sender(r['metadata'], mine)
                    if who:  # a message says who it is from ("From Example Energy"), not its subject
                        x['source']['from'] = who
                elif x.get('event_id'):
                    x['source'] = {'gone': True}
        found['areas'] = todo_areas.areas(self.config.get('accounts') or [])
        return found
