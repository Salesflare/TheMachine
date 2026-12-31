"""Meeting writes in the service (machine/briefings/writer.py writes them): the queue a meeting note or a calendar change waits in,
its worker and one run with the model (meeting_write_run), resumed after a restart, and the scan that queues The
Machine's own notes for every meeting whose notes or transcript arrived (meeting_notes_step); and the meeting_notes tool that reads
and adds a meeting's Notes and Transcript. Moved out of assistant.App as is. A mixin of assistant.App (APP_MIXINS)."""
import datetime as dt
import hashlib
import json
import logging
import re
import sqlite3
import threading
import time

from machine.sending import calendar_writes
import i18n
from machine import locale_prefs
from machine.sources.calendar import calendar_write_events
from machine.sources.calendar_ahead import is_ahead
from machine.text import encoded
from machine.meetings import meeting_notes
from machine.briefings import titles as meeting_titles
from machine.briefings import writer as meeting_writer
from machine import owner_name
from machine import notify
from models import background_model, has_model
from machine.sources.reading import CALENDAR_SERVICES, credential, gog_read
from timeutil import local_tz, now
from machine.owner_error import OwnerError
import timeutil

LOG = logging.getLogger('personal-assistant')


class MeetingWritesApp:
    ACTIONS = {}  # its actions are still App.action's own branches

    # ------------------------------------------------------------------ The Machine's notes of a meeting (machine/briefings/writer.py)
    MEETING_WRITE_SECONDS = 600  # one model turn on a part of a long transcript
    MEETING_NOTES_EVERY = 600  # how often arrived notes and transcripts are looked for

    def meeting_write(self, args):
        """Try again on the Calendar, after The Machine couldn't write a meeting's notes: queue them on the service once
        more. Only for a meeting with notes or a transcript to write from. The job's view."""
        calendars = [a['id'] for a in self.config['accounts'] if a.get('service') in CALENDAR_SERVICES]
        if not getattr(self, 'notes_model', None) and not has_model(self.config):
            raise OwnerError(i18n.t('Writing notes needs a model. Set one up in Settings, Model.'))
        with self.store.connect() as db:
            event = meeting_notes.meeting(db, args.get('event_id'))
            if not event or event['account_id'] not in calendars:
                raise OwnerError('That meeting is not there anymore')
            meeting_writer.source(db, event['id'])  # raises when there is nothing to write from
            db.execute('BEGIN IMMEDIATE')
            found = meeting_writer.start(db, event['id'], now())
        self.meeting_write_kick()
        return {'event_id': event['id'], 'writing': found}

    def meeting_notes_step(self, every=MEETING_NOTES_EVERY):
        """About every ten minutes: a meeting whose notes or transcript arrived (any source) gets The Machine's own
        notes, SETTLE later so the rest of its record comes first (meeting_writer.due)."""
        if time.monotonic() - self.__dict__.get('meeting_notes_at', -every) < every:
            return []
        self.meeting_notes_at = time.monotonic()
        if not getattr(self, 'notes_model', None) and not has_model(self.config, wait=False):
            return []
        self.wear_notes_left()
        calendars = [a['id'] for a in self.config.get('accounts', []) if a.get('service') in CALENDAR_SERVICES]
        try:
            with self.store.connect() as db:
                found = meeting_writer.due(db, dt.datetime.fromisoformat(now()), calendars)
                if found:
                    db.execute('BEGIN IMMEDIATE')
                    for event_id in found:
                        meeting_writer.start(db, event_id, now(), until=time.time() + meeting_writer.SETTLE)
        except sqlite3.Error as error:
            LOG.warning('meeting notes scan error=%s', type(error).__name__)
            return []
        if found:
            LOG.info('meeting notes queued=%d', len(found))
            self.meeting_write_kick()
        return found

    def meeting_write_kick(self):
        """Make sure the writer runs: one thread, started when there is work and gone when there is none."""
        if not hasattr(self, '_meeting_write_lock'):
            self._meeting_write_lock, self._meeting_write_thread = threading.Lock(), None
        with self._meeting_write_lock:
            wake = getattr(self, 'meeting_write_wake', None)
            if wake:
                wake.set()
            if self._meeting_write_thread is None:
                self.meeting_write_wake = threading.Event()
                self._meeting_write_thread = threading.Thread(target=self.meeting_write_worker, name='meeting-notes', daemon=True)
                self._meeting_write_thread.start()

    def meeting_write_worker(self):
        while not (getattr(self, 'stop', None) and self.stop.is_set()):
            with self._meeting_write_lock:
                with self.store.connect() as db:
                    job = meeting_writer.next_job(db, time.time())
                if job is None:
                    self._meeting_write_thread = None
                    return
                self.meeting_write_wake.clear()
            event_id, wait = job
            if wait > 0:
                self.meeting_write_wake.wait(min(wait, 600))
                with self.store.connect() as db:
                    db.execute("UPDATE meeting_writes SET status='queued' WHERE event_id=? AND status='waiting' AND COALESCE(until,0)<=?", (event_id, time.time()))
                continue
            try:
                self.meeting_write_run(event_id)
            except Exception as error:  # noqa: BLE001 - one meeting's failure never stops the others
                LOG.warning('meeting notes not written error=%s', type(error).__name__)
                with self.store.connect() as db:
                    meeting_writer.mark(db, event_id, now(), status='failed', error='failed')

    def meeting_write_model(self, prompt, usage=None):
        """One turn on the owner's model for notes: the cheaper background model when there is one."""
        swap = background_model(self.config)
        from machine.help import chat as help_chat
        import model_service
        try:
            return model_service.run(self.config, prompt, '/'.join(swap) if swap else None, timeout=self.MEETING_WRITE_SECONDS, purpose='meeting_notes', usage=usage)
        except help_chat.Unavailable:
            raise OSError from None

    def meeting_write_context(self, event_id):
        """What the notes read next to what was said (meeting_writer.context): the people as the Graph knows them, the
        earlier meetings with them and the open promises and to-dos (as a briefing reads them), and the files emailed
        around the meeting and the owner's documents that fit it, under the owner's rules, on the meeting's side only."""
        from machine.search import attachment_passages
        from machine.graph import core as graph
        from machine.briefings import prep as meeting_prep
        from machine.search import passages
        from machine.people import person_summary
        from machine.sources.calendar import calendar_owned
        from machine.store.review import CARD_OPEN
        sides = {a['id']: graph.account_side(a) for a in self.config.get('accounts', []) if a.get('id')}
        with self.store.connect() as db:
            event = meeting_notes.meeting(db, event_id)
            if not event:
                return {}
            meta = json.loads(event['metadata'] or '{}')
            emails, domains = self.meeting_prep_owner(db)
            side = sides.get(event['account_id'])
            accounts = sorted(a for a in sides if sides[a] == side)
            people = meeting_writer.participants(db, meta, emails, domains, graph.resolve)
            start = meeting_notes.stamp(event['occurred_at'])
            prep = {'id': event['id'], 'account_id': event['account_id'], 'key': '', 'title': ' '.join(str(event['title'] or '').split())[:200],
                    'body': str(event['body'] or ''), 'start': start, 'meta': meta,
                    'guests': meeting_prep.outside_guests(meta, emails, domains)[:meeting_prep.GUESTS]}
            if not prep['guests']:
                prep = {**prep, 'team': meeting_prep.colleagues(meta, emails, domains)}
            evidence = meeting_prep.evidence(db, prep, side, sides, emails, domains, start, CARD_OPEN, calendar_owned, graph.resolve,
                                             person_summary.prep_lines, graph.excerpt) if start and (prep['guests'] or prep.get('team')) else {}
            nodes = [p['node'] for p in people if p.get('node')]
            mails = meeting_writer.file_emails(db, event, nodes, accounts)
            words = ' '.join([prep['title'], *dict.fromkeys(p['organization'] for p in people if p.get('organization'))])
            docs = meeting_writer.documents(db, event, nodes, accounts, words)
            names = meeting_writer.known_names(db, nodes)
            owner = owner_name.written(self.owner_full_name())
        rows = {r['id']: r for r in self.store.events(accounts, event_ids=[*mails, *docs], kinds=[*attachment_passages.KINDS, *passages.KINDS])} if accounts and (mails or docs) else {}
        with self.store.connect() as db:
            if mails:  # an email's files under the email's own rules (an exclusion, a private thread, the other side's thread)
                parts = [{'event_id': i, 'text': ''} for i in mails if i in rows]
                kept = {p['event_id'] for p in attachment_passages.allowed(db, self.config, rows, parts, side)}
                rows = {i: r for i, r in rows.items() if i in kept or i in docs}
            found = meeting_writer.files(db, [i for i in mails if i in rows], rows, [a.get('title') for a in meta.get('attachments') or [] if isinstance(a, dict)],
                                         [i for i in docs if i in rows])
        return meeting_writer.context(people, evidence, found, owner, names)

    def meeting_write_run(self, event_id):
        """Write one meeting's notes, The Machine's own, with context: its transcript in parts when it is long, then the
        notes in one turn, saved next to the owner's and the app's. Waits (status waiting, until) while a usage limit
        holds. Logs what the turns used."""
        stand_in = getattr(self, 'notes_model', None)  # a stand-in in the sandbox and tests: (config, prompt)
        used = []
        run = (lambda prompt: stand_in(self.config, prompt)) if stand_in else (lambda prompt: self.meeting_write_model(prompt, used))
        parts_done = getattr(self, '_meeting_write_parts', None)
        if parts_done is None:
            parts_done = self._meeting_write_parts = {}
        with self.store.connect() as db:
            try:
                meeting, text, minutes, app_notes = meeting_writer.source(db, event_id)
            except ValueError:  # the notes, the transcript or the meeting went: nothing to write
                meeting_writer.finish(db, event_id)
                parts_done.pop(event_id, None)
                return
            pieces = meeting_writer.chunks(text) if text else []
            total = len(pieces) + 1 if len(pieces) > 1 else 1
            own = meeting.get('via') in meeting_notes.OWN_RECORDINGS
            if own:  # the owner recorded it: a step nobody took is theirs
                meeting['recorded_by'] = owner_name.told(self.config, db)
            meeting_writer.mark(db, event_id, now(), status='running', total=total, until=None, error=None)
        try:
            context = self.meeting_write_context(event_id)
        except (sqlite3.Error, OSError, ValueError, TypeError, KeyError) as error:  # notes without context beat none
            LOG.warning('meeting notes context error=%s', type(error).__name__)
            context = {}
        meeting['people'] = bool(context.get('people'))
        lang = locale_prefs.language_of(self.config)
        notes_of = parts_done.setdefault(event_id, [])
        sent = []

        def turn(prompt):
            # Background work, within the budget; the owner's own recording is theirs, waited on like a Help turn
            paused = self.background_pause(owner=True) if own else self.background_pause(job='meeting-notes')
            if paused:
                with self.store.connect() as db:
                    meeting_writer.mark(db, event_id, now(), status='waiting', until=float(paused.get('until') or time.time() + 900))
                return None
            sent.append(len(prompt))
            try:
                return run(prompt)
            except OSError:
                paused = self.background_pause(owner=True)  # the limit came on during this turn: wait for it
                with self.store.connect() as db:
                    if paused:
                        meeting_writer.mark(db, event_id, now(), status='waiting', until=float(paused.get('until') or time.time() + 900))
                    else:
                        meeting_writer.mark(db, event_id, now(), status='failed', error='model')
                return None

        if len(pieces) > 1:
            for index, piece in enumerate(pieces, 1):
                if index <= len(notes_of):
                    continue
                answer = turn(meeting_writer.part_prompt(meeting, minutes, piece, index, len(pieces), lang))
                if answer is None:
                    return
                notes_of.append(meeting_writer.clean_notes(answer)[:meeting_writer.PART_CHARS * 2])
                with self.store.connect() as db:
                    meeting_writer.mark(db, event_id, now(), done=len(notes_of))
            body, from_parts = '\n\n'.join(f'### Part {i}\n{n}' for i, n in enumerate(notes_of, 1)), True
        else:
            body, from_parts = text, False
        answer = turn(meeting_writer.notes_prompt(meeting, minutes, body, lang, from_parts, context, app_notes))
        if answer is None:
            return
        files = context.get('files') or []
        notes = meeting_writer.written(answer, files)
        with self.store.connect() as db:
            if not notes:
                meeting_writer.mark(db, event_id, now(), status='failed', error='empty')
                return
            db.execute('BEGIN IMMEDIATE')
            parts_done.pop(event_id, None)
            try:
                more = meeting_writer.source(db, event_id)[1] != text
            except ValueError:   # it went meanwhile: what was written stays, as before
                more = False
            if more:   # a second recording of this meeting (or the rest of its transcript) came in while this was written: from all of it, once
                meeting_writer.mark(db, event_id, now(), status='queued', done=0)
                return
            write = meeting_notes.plan_ours(db, event_id, notes, now(), 'transcript' if text else 'notes',
                                            {'checked': [f['name'] for f in files]} if files else None)
            saved = self.store.save_meeting_notes(db, write) if write else {}
            meeting_writer.finish(db, event_id)
        tokens_in = sum(u.get('input', 0) for u in used) or sum(sent) // 4  # a turn that doesn't say: about 4 characters a token
        tokens_out = sum(u.get('output', 0) for u in used)
        got = meeting_writer.details(answer)
        LOG.info('meeting notes written parts=%d from=%s type=%s files=%d checks=%d people=%d earlier=%d names_fixed=%d names_likely=%d '
                 'speakers=%d learned=%d tokens_in=%d tokens_out=%d counted=%s',
                 len(pieces), 'transcript' if text else 'notes', got['type'], len(files), meeting_writer.checked(notes), len(context.get('people') or ()),
                 len(context.get('earlier') or ()), got['fixed'], got['likely'], got['speakers'], got['learned'], tokens_in, tokens_out, bool(used))
        if own and saved.get('notes_id'):  # where to find them (machine/app/wear.py)
            self.wear_notes_ready(saved['notes_id'], i18n.t('Notes from {}', notify.clip(meeting['title'] or i18n.t('Meeting'), 70)))
        if getattr(self, 'graph_dirty', None):
            self.graph_dirty.set()

    def meeting_write_resume(self):
        """At the start: notes that were being written go on (from the start of the transcript)."""
        try:
            with self.store.connect() as db:
                left = meeting_writer.resume(db, now())
        except sqlite3.Error as error:
            LOG.warning('meeting notes resume error=%s', type(error).__name__)
            return
        if left:
            self.meeting_write_kick()

    def meeting_notes(self, args, owner_dashboard=False, limit=meeting_notes.READ_CHARS):
        """A meeting's Notes and Transcript (machine/meetings/meeting_notes.py). Without event_id: the meetings of a day (day, YYYY-MM-DD,
        today when left out; query narrows them by title), to find the one. With event_id: both, added ones and Zoom's
        (field reads only one, offset reads on). With text: add to field (notes when left out; append:true below what it
        has), or remove:true. Saving never moves text to the other field. The owner adds them on the meeting in the
        Calendar, a Do it run or the owner's chat with its tool; a signal review only reads them, since what it reads
        can't tell it what to write."""
        writes = 'text' in args or args.get('remove') is True
        session = str(args.get('_notes_session') or '')
        if writes and not owner_dashboard and re.match(r'agent:main:assistant-review-(?!preparation-)', session):
            raise ValueError('Reviews read meeting notes; the owner or a Do it run adds them')
        calendars = [a['id'] for a in self.config['accounts'] if a.get('service') in CALENDAR_SERVICES]
        if args.get('event_id') in (None, ''):
            day = str(args.get('day') or timeutil.clock(local_tz()).date().isoformat())
            try:
                first = dt.date.fromisoformat(day)
            except ValueError:
                raise ValueError('day is YYYY-MM-DD') from None
            ahead = self.calendar_ahead(*(dt.datetime.combine(first + dt.timedelta(days=n), dt.time(), local_tz()) for n in (0, 1)), only=calendars)
            with self.store.connect() as db:
                found = meeting_notes.meetings_on(db, calendars, day, local_tz(), str(args.get('query') or '')[:200], ahead)
                return {'day': day, 'meetings': self.titles_for_run(db, found, session, ahead.rows), **self.calendar_past_end(first, 1, found=ahead)}
        if is_ahead(args['event_id']) or is_ahead(calendar_writes.event_number(args['event_id'])):
            if not writes:
                return {'event_id': args['event_id']}  # not stored, so nothing was added to it
            args = {**args, 'event_id': self.calendar_stored(args['event_id'])}
        with self.store.connect() as db:
            event = meeting_notes.meeting(db, args.get('event_id'))
            if not event or event['account_id'] not in calendars:
                raise ValueError('No meeting with that event_id. Find it with day (and query) first')
            if not writes:
                try:
                    offset = max(0, int(args.get('offset') or 0))
                except (TypeError, ValueError):
                    raise ValueError('offset is a number') from None
                found = meeting_notes.read(db, event['id'], offset, limit, args.get('field') or None)
                if owner_dashboard and not args.get('field'):  # the Calendar: The Machine's notes, while it writes (machine/briefings/writer.py)
                    found['writing'] = meeting_writer.view(db, event['id'])
                return {**found, **self.titles_for_run(db, [{'event_id': event['id'], 'title': event['title']}], session)[0]}
            field = args.get('field') or 'notes'
            meeting_notes.field_kind(field)
            text = '' if args.get('remove') is True else args.get('text')
            if not isinstance(text, str) or (not text.strip() and args.get('remove') is not True):
                raise ValueError('text is the notes or transcript, as Markdown; remove:true takes them off')
            db.execute('BEGIN IMMEDIATE')
            saved, write = meeting_notes.plan(db, event['id'], text, 'owner' if owner_dashboard else 'machine', now(), args.get('append') is True, field)
            if write:
                saved.update(self.store.save_meeting_notes(db, write))
            saved.update(self.titles_for_run(db, [{'event_id': event['id'], 'title': event['title']}], session)[0])
        if getattr(self, 'graph_dirty', None):
            self.graph_dirty.set()  # the notes show on the timelines of the people in the meeting
        return saved

    def titles_for_run(self, db, found, session, ahead=()):
        """A day's meetings as the run that asks may read them: a to-do's gets a title only where its start would (meeting_titles.on_side). One
        it found by name keeps its event_id, so notes still go on the right meeting."""
        run = re.match(r'agent:main:assistant-review-preparation-(\S+)', session)
        if not run or not found:
            return found
        todo = db.execute('SELECT suggestion_id FROM preparations WHERE job_id=? OR session_job_id=? UNION ALL SELECT suggestion_id FROM preparation_runs WHERE session_job_id=? LIMIT 1',
                          (run[1],) * 3).fetchone()
        accounts = dict(db.execute('SELECT id,account_id FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps([m['event_id'] for m in found]),)).fetchall())
        accounts.update((r['id'], r['account_id']) for r in ahead)
        titles = meeting_titles.on_side(db, {m['event_id']: (accounts.get(m['event_id']), m['title']) for m in found}, self.lookup_side(todo[0]) if todo else None, ahead)
        return [{**m, 'title': titles[m['event_id']]} for m in found]

    def calendar_write(self, args, transport=None):
        """The Calendar form's Add, Save or Delete: the owner filled it in and tapped it, so this one change runs now.
        request_id is the tap: the same id again is that same write (a create keeps its Google event id), never a second.
        guests: who the owner invited; the form listed them above a button that said how many (invite), so a list that
        doesn't match that count is refused, and nobody gets an invite without that tap."""
        request_id = str(args.get('request_id') or '')
        if not re.fullmatch(r'[a-f0-9-]{16,64}', request_id):
            raise ValueError('Invalid request')
        change = {k: v for k, v in args.items() if k in calendar_writes.KEYS - {'kind', 'label'}}
        if args.get('guests'):
            if not isinstance(args['guests'], list) or args.get('invite') != len(args['guests']):
                raise OwnerError('Check who gets an invite and tap again. Nothing was sent.')
            change['guests'] = args['guests']
        if change.get('event'):
            change['event'] = self.calendar_stored(change['event'])
        with self.store.connect() as db:
            done = db.execute('SELECT status,result FROM calendar_writes WHERE id=?', (request_id,)).fetchone()
            if done and done['status'] == 'done':
                return {'status': 'done', 'duplicate': True}
            if done and done['status'] == 'sending':
                raise OwnerError('That change is still going through.')
            events = calendar_write_events(db, [change.get('event')], self.owner_emails())
        action = calendar_writes.validate({'kind': 'calendar', **change}, self.config, events, invite=True)
        transport = transport or calendar_writes.CalendarTransport(self.config, credential, gog_read)
        transport.preflight(action)
        stamp = now()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if db.execute("SELECT 1 FROM calendar_writes WHERE id=? AND status IN ('sending','done')", (request_id,)).fetchone():
                raise OwnerError('That change is still going through.')
            db.execute('INSERT INTO calendar_writes(id,account_id,op,payload,status,created_at,updated_at) VALUES(?,?,?,?,?,?,?) '
                       "ON CONFLICT(id) DO UPDATE SET status='sending',payload=excluded.payload,error=NULL,updated_at=excluded.updated_at",
                       (request_id, action['account_id'], action['op'], hashlib.sha256(encoded(action).encode()).hexdigest(), 'sending', stamp, stamp))
        job = {'id': request_id}
        try:
            result = transport.send(action, job)
        except Exception:  # noqa: BLE001 - unknown outcome: read it back below
            result = {}
        if not result.get('message_id') and not result.get('rejected'):
            try:
                result = transport.reconcile(action, job) or result
            except Exception:  # noqa: BLE001
                pass
        status = 'done' if result.get('message_id') else 'failed' if result.get('rejected') else 'uncertain'
        error = {'done': None, 'failed': f"Google Calendar refused it (error {result.get('rejected')}). Nothing was changed.",
                 'uncertain': 'I couldn’t confirm the change. Check the calendar before you try again.'}[status]
        with self.store.connect() as db:
            db.execute('UPDATE calendar_writes SET status=?,result=?,error=?,updated_at=? WHERE id=?',
                       (status, result.get('message_id'), error, now(), request_id))
        if status == 'done':
            self.calendar_keep(action['account_id'], result['message_id'].removeprefix('calendar:'), action['op'] == 'delete', transport)
        return {'status': status, 'error': error, 'op': action['op'], 'calendar': action['calendar_name'], 'invited': len(action.get('guests') or ()),
                'code': result.get('rejected')}

    def calendar_write_undo(self, request_id, transport=None):
        """Undo on an event one tap added (calendar_write, a create without guests): it leaves the calendar, nobody told
        (sendUpdates none). Not when it has guests by now: the owner changes that in the calendar itself, so they hear.
        False when that tap added nothing (or it was taken back already)."""
        with self.store.connect() as db:
            row = db.execute("SELECT account_id FROM calendar_writes WHERE id=? AND op='create' AND status='done'", (request_id,)).fetchone()
        if not row:
            return False
        account = calendar_writes.account_for(self.config, row['account_id'])
        transport = transport or calendar_writes.CalendarTransport(self.config, credential, gog_read)
        google_id = calendar_writes.event_id(request_id)
        try:
            event = transport.event(account, google_id)
        except Exception:  # noqa: BLE001 - a read that failed: nothing is deleted blind
            raise OwnerError(i18n.t('I couldn’t check your calendar. Nothing was changed.')) from None
        if event and event.get('status') != 'cancelled':
            if any(not a.get('self') for a in event.get('attendees') or []):
                raise OwnerError(i18n.t('That event has guests now. Change it in the calendar itself. Nothing was changed.'))
            status, _ = transport.write(account, 'events.delete', {'eventId': google_id})
            if status not in (None, 404, 410):
                raise OwnerError(i18n.t('I couldn’t remove it. Check your calendar.'))
        with self.store.connect() as db:
            db.execute("UPDATE calendar_writes SET status='undone',updated_at=? WHERE id=?", (now(), request_id))
        self.calendar_keep(row['account_id'], google_id, True, transport)
        return True
