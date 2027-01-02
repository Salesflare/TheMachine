"""Wear OS companion app (mobile/android/wear): talks only through the owner's phone app, under the owner's sign-in.

- Talk on the watch is the dashboard's own Talk live, run by the phone app (wear-talk-bridge.js): nothing here.
- wear_todos: returns the "For you" count and its whole list (title, one-line summary, due) using the same rules as
  the dashboard and phone notifications, plus the next meetings (next_meetings), so the watch answers "What's next?"
  or "What's my next meeting?" by itself, without a model. Each says its lead (do or draft) when that is plain from its
  row, so its button is there at once; what one to-do offers, its chat and its draft are machine/app/wear_todo.py.
- wear_add / wear_undo_add: Add a to-do by voice on the watch: the spoken words become a to-do as New to-do makes it,
  once per watch id however often the phone asks again; its Undo takes it back while it is still new.
- wear_meeting_chunk: accepts one 16 kHz mono 16-bit WAV audio chunk from a watch meeting recording, transcribes it
  with the engine Voice input picks (VoiceApp.voice_transcribe: OpenAI, else this Machine's own), discards the audio immediately, keeps only the text segment in bounded
  memory, and returns the text so the phone and watch can delete the audio as soon as the Machine confirms receipt.
- Listen all day (an owner-only experiment, wear_listen_all_day in config.json; wear_todos says listen only then): the
  watch keeps only voice and sends each piece of talk as its own recording (session listen_...) through the same two
  actions, so a piece during a calendar meeting joins that meeting. The rest is heard in passing, not a recording the
  owner chose: a piece that follows the last one within JOIN_GAP joins its conversation (_earlier_piece), one transcript
  and one note per conversation, kept quietly as a signal for the review, Graph and search; no to-do points to them,
  and only a real follow-up in them becomes one, through the review. With the experiment off, pieces are refused.
  Richer notes (listen_richer_notes, another owner-only experiment on top, _wear_richer): a piece joins only a meeting the
  owner is going to (_going), heard (meeting_notes.plan), so the meeting app's own transcript comes first and its notes
  wait for the meeting's end (meeting_writer.due); its time runs from the meeting's start.
- wear_meeting_finish: joins the session's transcript segments, matches the recording to the calendar meeting happening
  at that time when exactly one meeting overlaps it (meeting_notes.match, overlap_only: time is its only evidence),
  else keeps it as its own notes; saves the verbatim transcript through meeting_notes and
  Store.save_meeting_notes, and starts structured note generation (meeting_writer) so notes and follow-up to-dos flow
  through the same pipeline other meeting notes use. The owner recorded it, so a step nobody else took on is theirs
  (meeting_writer._recorder); once the notes are written, wear_notes_ready points to them with a to-do (not for Listen
  all day's conversations).
- The desktop app records meetings through the same two actions, under the owner's sign-in: via 'desktop' (kept with
  the transcript, meeting_notes.OWN_RECORDINGS), and event_id, the calendar meeting it offered to record (desk.call),
  which names the meeting where time alone can't. The phone app records the same way, via 'phone', with event_id
  when it offered "Record <meeting>?" for an in-person meeting (wear_meetings, desk.in_person)."""
from __future__ import annotations

import base64
import datetime as dt
import hashlib
import io
import json
import logging
import re
import sqlite3
import threading
import time
import wave
from concurrent.futures import Future

from machine.agents import jobs as agent_jobs
from machine.people import person_birthday
from machine.runs import preparation_state
import i18n
import next_actions
from machine import locale_prefs
from machine.meetings import meeting_mail
from machine.meetings import meeting_notes
from machine.briefings import prep as meeting_prep
from machine.briefings import writer as meeting_writer
from machine import feature_flags, notify
from machine.todos import priority
from machine.todos import still_needed
from machine.voice import voice_input
from machine.voice import voice_labels
from machine.actions import WEAR_ACTIONS
from machine.app.new_cards import owner_card_area
from machine.app.wear_todo import WearTodo
from machine.credentials import quiet
from machine.cards import NOT_FOR_OWNER_SQL
from machine.text import code_text
from machine.delivery import desk
from machine.delivery.push import app_next_step, app_wake
from machine.sources.calendar import calendar_owned
from machine.owner_error import OwnerError
from machine import owner_name, table_names, todo_kinds, todo_states
from models import has_model
from machine.sources.reading import CALENDAR_SERVICES
from timeutil import local_tz, now

LOG = logging.getLogger('personal-assistant')

SESSION_ID = re.compile(r'[A-Za-z0-9_-]{8,64}')
TODOS_LIMIT = 100  # the whole For you list in practice; keeps the phone's answer and the watch's data item small
TITLE_CHARS = 80
SUMMARY_CHARS = 120
MAX_SESSIONS = 8
MAX_CHUNKS = 245      # 2 hours at 30 s per chunk, with room for rounding
MAX_SECONDS = 7300    # 2 hours + rounding
SESSION_TTL = 4 * 3600
SEGMENT_CHARS = 8000
ADD_ID = re.compile(r'wear-[A-Za-z0-9-]{4,59}')  # the phone's own check (WearBridgeLogic.DECISION_ID)
UNDO_ADD_MINUTES = 10
LISTEN_KEY = 'wear_listen_all_day'
NOTES_TRIES = 3  # failed turns for one recording's notes before it is left with its transcript
LISTEN_PREFIX = 'listen_'  # a Listen all day piece's session (ListenService on the watch)
NOTES_KEY = 'listen_richer_notes'  # richer Listen all day notes (_wear_richer), an owner-only experiment on top of it
JOIN_GAP = dt.timedelta(minutes=3)  # Listen pieces closer together than this are one conversation (_earlier_piece)
MEETINGS_LIMIT = 3  # the next one, plus the ones after it for when it has ended before the next push


def _wear_add_card(add_id):
    """The to-do id a watch add takes: from the watch's id for it, so the same add is one to-do however often it's asked."""
    add_id = str(add_id or '')
    if not ADD_ID.fullmatch(add_id):
        raise ValueError('id is the watch\'s wear- id for this add')
    return hashlib.sha256(('wear-add:' + add_id).encode()).hexdigest()[:16]


def _read_wav_pcm(data):
    """(frames, seconds) from 16 kHz mono 16-bit WAV; raises OwnerError on bad format or overlong chunk."""
    try:
        with wave.open(io.BytesIO(data)) as clip:
            if clip.getnchannels() != 1 or clip.getsampwidth() != 2 or clip.getframerate() != voice_input.RATE:
                raise OwnerError('That recording couldn’t be read. Try again.')
            frames = clip.readframes(clip.getnframes())
    except (wave.Error, EOFError) as error:
        raise OwnerError('That recording couldn’t be read. Try again.') from error
    seconds = len(frames) / (voice_input.RATE * 2)
    if seconds > voice_input.MAX_SECONDS + 5:
        raise OwnerError(f'Recordings can be up to {voice_input.MAX_SECONDS // 60} minutes.')
    return frames, seconds


def _format_stamp(total_seconds):
    total = max(0, int(total_seconds))
    hours, rem = divmod(total, 3600)
    minutes, secs = divmod(rem, 60)
    return f'{hours}:{minutes:02d}:{secs:02d}' if hours else f'{minutes:02d}:{secs:02d}'


def _join_transcript(chunks, offset=0.0):
    """Build a clean timestamped transcript from ordered {seq, text, seconds} segments; offset: seconds its first one
    starts after the conversation it continues began (a Listen piece, _earlier_piece)."""
    lines, elapsed = [], max(0.0, offset)
    for seq in sorted(chunks):
        seg = chunks[seq]
        text = voice_input.clean(seg.get('text') or '')
        if seg.get('turns'):  # voice labels: a line per turn, "You: ..." or "Speaker 2: ..." (_wear_heard)
            lines += [f'[{_format_stamp(elapsed + start)}] {who}: {said}' for start, who, said in seg['turns']]
        elif text:
            lines.append(f'[{_format_stamp(elapsed)}] {text}')
        elapsed += max(0.0, float(seg.get('seconds') or 0.0))
    joined = '\n\n'.join(lines).strip()
    return joined[:meeting_notes.MAX_CHARS].rstrip()


def _earlier_piece(db, account_id, via, started_at):
    """(row, metadata) of the conversation a Listen piece continues: the latest Listen transcript on this account that
    ended less than JOIN_GAP before this piece started (the watch cuts pieces at pauses and at its 10 minutes); None when
    there is none, so the piece starts a conversation of its own."""
    row = db.execute("SELECT id,source_id,title,body,metadata FROM events WHERE account_id=? AND kind=? AND deleted=0 "
                     "AND source_id LIKE ? ESCAPE '!' ORDER BY occurred_at DESC,id DESC LIMIT 1",
                     (account_id, meeting_notes.TRANSCRIPT, f'{via}:listen!_%:transcript')).fetchone()
    if not row:
        return None
    try:
        meta = json.loads(row['metadata'] or '{}')
    except ValueError:
        return None
    began, ended, start = (meeting_notes.stamp(v) for v in (meta.get('start_at'), meta.get('end_at'), started_at))
    if not (began and ended and start) or start < began or start - ended > JOIN_GAP:
        return None
    return row, meta


def _iso_utc(value, fallback):
    parsed = meeting_notes.stamp(value) if value else None
    return (parsed or meeting_notes.stamp(fallback)).astimezone(dt.timezone.utc).isoformat()


def _during(event, started_at, ended_at):
    """Whether a recording from started_at to ended_at overlaps the calendar meeting (an events row)."""
    start = meeting_notes.stamp(event['occurred_at'])
    try:
        end = meeting_notes.stamp(json.loads(event['metadata'] or '{}').get('end_at'))
    except ValueError:
        end = None
    end = end or (start and start + dt.timedelta(hours=1))
    began, ended = meeting_notes.stamp(started_at), meeting_notes.stamp(ended_at)
    return bool(start and began and ended and began < end and start < ended)


def _going(event):
    """Whether the owner is going to this calendar meeting (an events row): not canceled, declined or all day
    (meeting_prep.start_if_on), a meeting rather than a focus or out-of-office block (event_type), and theirs, not a
    colleague's on a shared calendar they aren't in (calendar_owned)."""
    start, meta = meeting_prep.start_if_on(event['occurred_at'], event['metadata'])
    return bool(start) and not meta.get('event_type') and calendar_owned(meta)


def _due_soon(row, local_now):
    if not row.get('due'):
        return False
    due_at = row.get('due_at')
    if due_at:
        parsed = meeting_notes.stamp(due_at)
        if parsed and parsed < local_now:
            return True
    tomorrow = (local_now + dt.timedelta(days=1)).date().isoformat()
    return str(row['due'])[:10] <= tomorrow


def next_meetings(db, current):
    """The owner's next calendar meetings for the watch's "What's my next meeting?", answered on the watch without a
    model: going on now or starting within a day, by start, at most MEETINGS_LIMIT, as [{'title', 'at', 'end'}] (ISO
    times). The owner's: their own calendar, or a shared one they organize or are invited to (calendar_owned);
    canceled, declined and all-day ones aren't one (meeting_prep.start_if_on). Titles as the watch shows to-do titles."""
    found = []
    for row in meeting_notes.candidates(db, current):
        start, meta = meeting_prep.start_if_on(row['occurred_at'], row['metadata'])
        if not start or not calendar_owned(meta):
            continue
        end = meeting_notes.stamp(meta.get('end_at')) or start + dt.timedelta(hours=1)
        if end > current and start <= current + dt.timedelta(days=1):
            found.append((start, end, row))
    found.sort(key=lambda f: (f[0], f[2]['id']))
    return [{'title': notify.clip(' '.join(str(row['title'] or '').split()), TITLE_CHARS), 'at': start.isoformat(), 'end': end.isoformat()}
            for start, end, row in found[:MEETINGS_LIMIT]]


WORKING_FOR = dt.timedelta(minutes=10)  # a run older than this no longer makes the watch's robot busy: it may hang
WEAR_ASKS_FOR = 24 * 3600  # seconds: a phone with a watch asks every 15 minutes, or far apart while it lies still
WAKE_GAP = 60  # seconds between two wakeups for the watch: they share the Machine's hourly pushes with its notifications
WATCH_TAG = 'watch-todos'


def _working(db, current):
    """The to-dos The Machine works on right now, for the robot on the watch: Do it pressed or changes asked, and the run
    (or the Claude Code or Codex job that took over) started within WORKING_FOR. One that still waits to start, is stuck
    or hangs doesn't count."""
    since = dt.datetime.fromisoformat(current) - WORKING_FOR
    runs = db.execute("SELECT p.suggestion_id,coalesce(p.started_at,p.created_at) FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id "
                      f"WHERE (p.status IN ('starting','running') OR {preparation_state.STEP_FIRST}) AND s.status IN {todo_states.sql(todo_states.PREPARING)}").fetchall()
    if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='agent_jobs'").fetchone():
        runs += db.execute("SELECT j.suggestion_id,coalesce(j.started_at,j.created_at) FROM agent_jobs j JOIN suggestions s ON s.id=j.suggestion_id "
                           f"WHERE j.status='running' AND s.status IN {todo_states.sql(todo_states.PREPARING)}").fetchall()
    return frozenset(r[0] for r in runs if r[1] and dt.datetime.fromisoformat(r[1]) > since)


def _first_look(row, blocked):
    """The words of a waiting to-do's Do it as the dashboard names it, from its row alone, and whether it writes something; None when more decides it (wear_todo)."""
    if row['status'] != 'pending' or blocked or row.get('owner_step') or row.get('skill_proposal') or row.get('preparation_status') or todo_kinds.close_only(row):
        return None
    label = next_actions.do_label(next_actions.visible_actions(row.get('next_action'), for_todo=True))
    return i18n.t(label), label != 'Do it'


# The open to-dos the watch may show, with coding agents' jobs or not (agent_jobs.shown_preparation)
_ON_WATCH = {handing: f'SELECT s.*,{agent_jobs.shown_sql(handing, card="s.id")} preparation_status,p.reason preparation_reason '
             f'FROM (SELECT * FROM suggestions WHERE status IN {todo_states.sql(todo_states.OPEN_NOT_SNOOZED)} AND NOT {NOT_FOR_OWNER_SQL} LIMIT 2000) s '
             'LEFT JOIN preparations p ON p.suggestion_id=s.id' for handing in (True, False)}


class WearApp(WearTodo):
    _wear_told = None  # (when the phone last asked for the watch, what was being worked on then): wear_wake_step
    _wear_woken = None  # when wear_wake_step last woke it
    ACTIONS = dict.fromkeys(WEAR_ACTIONS, 'wear_action')

    def wear_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner uses the watch app, through their own phone app')
        args = args if isinstance(args, dict) else {}
        return getattr(self, name)(args)

    def _wear_sessions(self):
        mine = self.__dict__  # setdefault: two first requests at once share one lock
        return mine.setdefault('_wear_lock', threading.Lock()), mine.setdefault('_wear_recordings', {})

    def _wear_mark_recording(self, session_id, over=False):
        """Says beside the database that a recording goes on (quiet.recording_mark), so no update stops the app under it.
        Not for Listen all day, which never ends."""
        mark = quiet.recording_mark(self.config)
        if mark is None or session_id.startswith(LISTEN_PREFIX):
            return
        try:
            mark.unlink(missing_ok=True) if over else mark.touch(mode=0o600)
        except OSError:
            LOG.warning('recording mark not written')

    def _wear_writing(self):
        """The sessions whose notes are being written now, for recordings that match no meeting."""
        return self.__dict__.setdefault('_wear_writing_now', set())

    def _wear_prune_locked(self, sessions, monotonic_now):
        stale = [sid for sid, s in sessions.items() if monotonic_now - s['updated'] > SESSION_TTL]
        for sid in stale:
            sessions.pop(sid, None)
        while len(sessions) > MAX_SESSIONS:
            oldest = min(sessions, key=lambda sid: sessions[sid]['updated'])
            sessions.pop(oldest, None)

    def wear_meetings(self, args):
        """The in-person meetings of the day ahead (desk.in_person), for the phone app's "Record <meeting>?" at their
        start; the phone asks again when it opens, on pushes and hourly, so a moved or canceled one follows. at and end
        in milliseconds since 1970, as the phone sets its alarm."""
        ms = lambda iso: int(dt.datetime.fromisoformat(iso).timestamp() * 1000)
        with self.store.connect() as db:
            found = desk.in_person(db, dt.datetime.fromisoformat(now()))
        return {'meetings': [{**m, 'at': ms(m['at']), 'end': ms(m['end'])} for m in found]}

    # ------------------------------------------------------------------ To-dos on the wrist

    def for_you(self):
        """(the to-dos under For you as the dashboard shows and counts them, in its order; the Fleet's asks there). Not in it:
        what waits on others, looks done, is snoozed or folded away (Still needed? without an answer), and Older."""
        current, tz = now(), local_tz()
        local_now = dt.datetime.fromisoformat(current).astimezone(tz)
        with self.store.connect() as db:
            rows = [dict(r) for r in db.execute(_ON_WATCH[agent_jobs.handing_off(db)])]
            folded = still_needed.folded(db, current, tz) if rows else set()
            rows = [r for r in rows if r['id'] not in folded]
            known = priority.annotate(db, rows, current, tz)  # the dashboard's tiers (machine/todos/priority.py), without its people weight
            still_needed.older(db, rows, current, tz, known)
        rows =[r for r in rows if not (r.get('older') and not _due_soon(r, local_now))]
        ordered = notify.open_order(rows, local_now)
        fleet = getattr(self, 'fleet', None)
        return ordered, fleet.summary()['waiting'] if fleet else 0

    def wear_todos(self, args):
        """Count of 'For you' to-dos and the list itself (title + one-line summary, up to TODOS_LIMIT) in the
        dashboard's order: the dashboard's For you count (dashboard/todos-for-you.js), so the watch and the phone app
        say the same number. That list has every open to-do, also one prepared ahead for later (deliver_after, shown
        with its time chip), and the Fleet's asks (the To-dos badge's own stand-in for them, fleet.summary; counted,
        not listed: the watch says how many wait on the phone). lead: its first button, only a first look at the row for
        the watch to draw at once; wear_todo says what it really offers."""
        ordered, asks = self.for_you()
        current = now()
        items = []
        for row in ordered[:TODOS_LIMIT]:
            blocked = row.get('preparation_status') == 'blocked'
            summary = notify.clip(app_next_step(row, blocked), SUMMARY_CHARS)
            item = {'id': row['id'], 'title': notify.clip(code_text(row.get('title')), TITLE_CHARS), 'summary': summary}
            if row.get('due'):
                item['due'] = str(row['due'])[:10]
            if lead := _first_look(row, blocked):
                item['lead'], item['writes'] = lead
            items.append(item)
        with self.store.connect() as db:
            working = _working(db, current)
            meetings = next_meetings(db, dt.datetime.fromisoformat(current))
            hat = person_birthday.hat_today(db)
        answer = {'count': len(ordered) + asks, 'todos': items, 'preparing': sum(r['id'] in working for r in ordered), 'meetings': meetings,
                  'updated_at': current}
        if feature_flags.on(self.config, 'robot_at_work'):
            for item in items:
                if item['id'] in working:
                    item.update(self._wear_doing(item['id']))
        if hat:
            answer['hat'] = True  # his party hat, all day: only this yes, never why or a date
        if self._wear_listening():
            answer['listen'] = True  # the watch offers Listen all day only then
        self._wear_told = (time.monotonic(), working)
        return answer

    def _wear_doing(self, suggestion_id):
        """What The Machine does on a running to-do right now, for the robot at work on the watch: its look (read, type or
        think) and the step in the owner's language; without a step yet, or a coding agent's job, only that he thinks."""
        try:
            steps = self.preparation_progress(suggestion_id)['steps']
        except OwnerError:  # a coding agent's job has no run of its own
            steps = []
        if not steps:
            return {'look': 'think'}
        look = steps[-1]['look']  # an older watch has no picture for searching: as reading, and sees says the rest
        return {'look': 'read' if look == 'search' else look, **({'sees': look} if look == 'search' else {}), 'step': i18n.t(steps[-1]['title'])}

    def wear_wake_step(self):
        """A run started, ended or hangs, and the watch doesn't know: the phone asks again now. A run that ends without a
        notification (a dashboard is open, or that notice is off) told the phone nothing, and the watch heard it only at
        the phone's 15-minute round. The wakeup is the one that takes a notification away (app_wake 'clear'), with a tag
        no notification has: the phone shows nothing and refreshes the watch. Only while a watch asks (WEAR_ASKS_FOR), once
        per change, and changes within WAKE_GAP go together."""
        at = time.monotonic()
        if not self._wear_told or at - self._wear_told[0] > WEAR_ASKS_FOR or (self._wear_woken is not None and at - self._wear_woken < WAKE_GAP):
            return
        with self.store.connect() as db:
            working = _working(db, now())
        if working != self._wear_told[1]:
            self._wear_told, self._wear_woken = (self._wear_told[0], working), at
            app_wake(self.store, self.config, 'clear', WATCH_TAG)

    def _wear_listening(self):
        """Listen all day, an owner-only experiment: only the owner's own config.json turns it on; never offered."""
        return self.config.get(LISTEN_KEY) is True

    def _wear_richer(self):
        """Richer Listen all day notes (NOTES_KEY in config.json, on top of Listen all day): a piece joins only a meeting
        the owner is going to, the meeting app's own transcript comes first, and the notes wait for the meeting's end."""
        return self._wear_listening() and self.config.get(NOTES_KEY) is True

    def _wear_check_listen(self, session_id):
        """A Listen all day piece (LISTEN_PREFIX) counts only while the experiment is on."""
        if session_id.startswith(LISTEN_PREFIX) and not self._wear_listening():
            raise OwnerError('Listen all day is off on this Machine.')

    # ------------------------------------------------------------------ Add a to-do by voice

    def wear_add(self, args):
        """Add a to-do from the watch: the owner's spoken words, as New to-do takes them (new_card). id: the watch's
        own id for this add (wear-…), kept while it waits for the phone. The to-do's id comes from it (_wear_add_card),
        so asking again after a lost answer gives the same to-do, never a second one."""
        text = ' '.join(str(args.get('text') or '').split())
        if not text:
            raise OwnerError(i18n.t('Say what needs doing'))
        card = _wear_add_card(args.get('id'))
        with self.store.connect() as db:
            made = db.execute('SELECT id,title FROM suggestions WHERE id=?', (card,)).fetchone()
        if not made:
            try:
                saved = self.new_card({'text': text}, suggestion_id=card)
                made = {'id': saved['id'], 'title': saved['title']}
            except sqlite3.IntegrityError:  # the same add, asked twice at once: the first one made it
                with self.store.connect() as db:
                    made = db.execute('SELECT id,title FROM suggestions WHERE id=?', (card,)).fetchone()
                if not made:
                    raise
        return {'id': made['id'], 'title': made['title']}

    def wear_undo_add(self, args):
        """Undo on the watch's Added: the to-do that add made (its id comes from the watch's id for the add) goes as if
        it was never added (Store.take_back_owner_card), while it is still new: open and untouched, within
        UNDO_ADD_MINUTES. Asked again after it went: done already. One still waiting on the watch never comes here: the
        watch drops it from its queue (WatchStore.undoAdd)."""
        self.store.take_back_owner_card(_wear_add_card(args.get('id')), UNDO_ADD_MINUTES)
        return {'ok': True}

    # ------------------------------------------------------------------ Meeting notes

    def _wear_transcribe(self, frames, seconds, language=''):
        """Transcribe 16 kHz mono 16-bit PCM with the engine Voice input picks (VoiceApp.voice_transcribe).
        Audio lives only in memory (or a private temp file deleted before returning)."""
        stand_in = getattr(self, 'wear_transcriber', None)
        if stand_in is not None:
            return stand_in(frames, seconds, language)
        with self.store.connect() as db:
            prefs = voice_input.prefs(db)
        if not prefs['language'] and language in voice_input.LANGUAGES:
            prefs = {**prefs, 'language': language}
        heard, _ = self.voice_transcribe(frames, seconds, prefs, away=False)
        if heard is None:
            return {'pending': True}
        return {'text': voice_input.clean(heard.get('text') or ''), 'language': heard.get('language') or prefs['language'] or None}

    def _wear_heard(self, frames, seconds, language, turns):
        """(heard, labeled turns) for one chunk. Without voice labels (turns None): the chunk's text, as always. With
        them: each turn's own stretch of audio transcribed on its own, cut halfway through the pause between turns, as
        [[start, "You" or "Speaker 2", text], ...] (voice_labels.speaker); one voice throughout: one transcription."""
        if not turns:
            return self._wear_transcribe(frames, seconds, language), None
        if len({who for _, _, who in turns}) == 1:
            heard = self._wear_transcribe(frames, seconds, language)
            text = voice_input.clean(heard.get('text') or '')
            return heard, ([[0.0, voice_labels.speaker(turns[0][2]), text]] if text else None)
        cuts = [0.0, *((a[1] + b[0]) / 2 for a, b in zip(turns, turns[1:])), seconds]
        found, detected = [], None
        for (start, end), (_, _, who) in zip(zip(cuts, cuts[1:]), turns):
            piece = frames[int(start * voice_input.RATE) * 2:int(end * voice_input.RATE) * 2]
            if len(piece) < 0.3 * voice_input.RATE * 2:
                continue
            heard = self._wear_transcribe(piece, len(piece) / (voice_input.RATE * 2), language or detected or '')
            if heard.get('pending'):
                return heard, None
            detected = detected or heard.get('language')
            text = voice_input.clean(heard.get('text') or '')
            if text:
                found.append([round(start, 2), voice_labels.speaker(who), text])
        return {'text': ' '.join(t for _, _, t in found), 'language': detected}, found or None

    def wear_meeting_chunk(self, args):
        """Receive and transcribe one audio chunk from a watch meeting recording, then discard the audio. A repeat that
        comes in meanwhile waits for that answer (or error) instead of going to the speech service again."""
        session_id = str(args.get('session_id') or '')
        if not SESSION_ID.fullmatch(session_id):
            raise ValueError('Invalid session_id')
        self._wear_check_listen(session_id)
        try:
            seq = int(args.get('seq'))
        except (TypeError, ValueError):
            raise ValueError('Invalid chunk_seq') from None
        if not 0 <= seq < MAX_CHUNKS:
            raise OwnerError('Recordings can be up to 2 hours.')
        try:
            raw = base64.b64decode(str(args.get('data') or ''), validate=True)
        except (ValueError, TypeError) as error:
            raise OwnerError('That recording couldn’t be read. Try again.') from error
        frames, seconds = _read_wav_pcm(raw)
        self._wear_mark_recording(session_id)
        lock, sessions = self._wear_sessions()
        hearing = self.__dict__.setdefault('_wear_hearing', {})  # the pieces being transcribed now
        with lock:
            self._wear_prune_locked(sessions, time.monotonic())
            existing = sessions.get(session_id)
            if existing and seq in existing['chunks']:
                seg = existing['chunks'][seq]
                return {'ok': True, 'session_id': session_id, 'seq': seq, 'text': seg['text'], 'seconds': seg['seconds'],
                        'language': existing.get('language'), 'duplicate': True}
            first = hearing.get((session_id, seq))
            if first is None:
                prior_seconds = sum(c['seconds'] for c in existing['chunks'].values()) if existing else 0.0
                if prior_seconds + seconds > MAX_SECONDS:
                    raise OwnerError('Recordings can be up to 2 hours.')
                mine = hearing[session_id, seq] = Future()
        if first is not None:
            answer = first.result()
            return {**answer, 'duplicate': True} if answer['ok'] else answer
        try:
            answer = self._wear_hear_chunk(args, session_id, seq, frames, seconds)
        except BaseException as error:
            with lock:
                hearing.pop((session_id, seq), None)
            mine.set_exception(error)
            raise
        with lock:  # its text is kept by now: a later repeat finds that
            hearing.pop((session_id, seq), None)
        mine.set_result(answer)
        return answer

    def _wear_hear_chunk(self, args, session_id, seq, frames, seconds):
        """Transcribe one piece and keep its text in the session: wear_meeting_chunk's answer."""
        lock, sessions = self._wear_sessions()
        turns, voices = None, None
        if seconds < 0.3:
            heard = {'text': '', 'language': args.get('language') or None}
        else:
            language = str(args.get('language') or '')
            if session_id.startswith(LISTEN_PREFIX) and voice_labels.on(self.config):
                with lock:
                    known = list(sessions.get(session_id, {}).get('voices') or [])
                labeled = self.voice_labels.turns(frames, known)
                if labeled:
                    turns, voices = labeled
            heard, turns = self._wear_heard(frames, seconds, language, turns)
            if heard.get('pending'):
                return {'ok': False, 'pending': True, 'session_id': session_id, 'seq': seq}
        text = voice_input.clean(heard.get('text') or '')[:SEGMENT_CHARS]
        with lock:
            self._wear_prune_locked(sessions, time.monotonic())
            session = sessions.setdefault(session_id, {'chunks': {}, 'started_at': args.get('started_at'), 'language': None, 'updated': time.monotonic()})
            session['chunks'][seq] = {'text': text, 'seconds': round(seconds, 2), **({'turns': turns} if turns else {})}
            if voices is not None:  # the other voices of this piece, only in memory, gone with it
                session['voices'] = voices
            session['updated'] = time.monotonic()
            if heard.get('language') and not session.get('language'):
                session['language'] = heard['language']
        kind = session_id.split('_', 1)[0] if session_id.startswith((LISTEN_PREFIX, 'wear_', 'phone_')) else 'other'
        LOG.info('wear meeting chunk kind=%s seq=%d seconds=%.0f chars=%d', kind, seq, seconds, len(text))
        return {'ok': True, 'session_id': session_id, 'seq': seq, 'text': text, 'seconds': round(seconds, 2),
                'language': heard.get('language')}

    def wear_meeting_finish(self, args):
        """Finalize a watch meeting recording: match to the calendar event when there is one, save transcript via
        meeting_notes, and start generating structured notes + follow-up to-dos. The watch, the phone and the desktop app
        ask again when the answer got lost: a recording saved already (its session_id) is answered and adds nothing."""
        session_id = str(args.get('session_id') or '')
        if not SESSION_ID.fullmatch(session_id):
            raise ValueError('Invalid session_id')
        self._wear_check_listen(session_id)
        stamp = now()
        lock, sessions = self._wear_sessions()
        with lock:
            session = sessions.pop(session_id, None)
            others = any(not sid.startswith(LISTEN_PREFIX) for sid in sessions)
        if not others and not session_id.startswith(LISTEN_PREFIX):
            self._wear_mark_recording(session_id, over=True)
        merged = dict((session or {}).get('chunks') or {})
        # Accept fallback segments from the phone (already transcribed by this Machine) in case the service restarted mid-meeting
        for item in args.get('segments') or []:
            if not isinstance(item, dict):
                continue
            try:
                seq = int(item.get('seq'))
            except (TypeError, ValueError):
                continue
            if 0 <= seq < MAX_CHUNKS and seq not in merged:
                merged[seq] = {'text': voice_input.clean(item.get('text') or '')[:SEGMENT_CHARS],
                               'seconds': max(0.0, min(float(item.get('seconds') or 0.0), voice_input.MAX_SECONDS + 5))}
        transcript = _join_transcript(merged)
        if not transcript:
            return {'ok': True, 'empty': True, 'matched': False, 'title': '', 'writing_notes': False}
        started_at = _iso_utc(args.get('started_at') or (session or {}).get('started_at'), stamp)
        ended_at = _iso_utc(args.get('ended_at'), stamp)
        duration = round(sum(float(c.get('seconds') or 0.0) for c in merged.values()))
        calendars = [a['id'] for a in self.config.get('accounts', []) if a.get('service') in CALENDAR_SERVICES]
        via = args.get('via') if args.get('via') in meeting_notes.OWN_RECORDINGS else meeting_notes.OWN_RECORDINGS[0]
        heard = session_id.startswith(LISTEN_PREFIX) and self._wear_richer()
        with self.store.connect() as db:
            probe = {'occurred_at': started_at, 'metadata': {'start_at': started_at, 'end_at': ended_at}}
            named = meeting_notes.meeting(db, args['event_id']) if type(args.get('event_id')) is int else None
            if named and not _during(named, started_at, ended_at):  # an offer kept past its meeting: time alone
                named = None
            if named:  # the meeting the desktop app asked to record (desk.call): that one, by its own id
                probe['metadata']['calendar_event_id'] = named['source_id']
            # else time is the only evidence here; heard in passing: only a meeting the owner is going to (not declined,
            # not a colleague's shared one they aren't in) counts, so one they skipped never takes a hallway talk
            matched = meeting_notes.match(db, probe, overlap_only=True, keep=_going if heard else None)
            db.execute('BEGIN IMMEDIATE')  # what is saved already is read and added to in one go: two asks can overlap
            if matched and db.execute("SELECT 1 FROM events WHERE kind='meeting.transcript' AND deleted=0 AND source_id=?",
                                      (f'{via}:{session_id}:transcript',)).fetchone():
                matched = None  # saved on its own before its meeting came in: it stays there
            if matched and calendars:
                event = meeting_notes.meeting(db, matched['id'])
                if event and event['account_id'] not in calendars:
                    event = None
            else:
                event = meeting_notes.meeting(db, matched['id']) if matched else None
            if event:
                prior = meeting_notes.added(db, event, meeting_notes.TRANSCRIPT)
                again = session_id in meeting_notes.recorded(prior)
                if heard:  # its time runs from the meeting's start, so the pieces read in order in one transcript
                    began = meeting_notes.stamp(event['occurred_at'])
                    transcript = _join_transcript(merged, (meeting_notes.stamp(started_at) - began).total_seconds() if began else 0.0)
                if not again:
                    _, write = meeting_notes.plan(db, event['id'], transcript, 'owner', stamp, append=bool(prior), field='transcript', via=via,
                                                  heard=heard, recording=session_id)
                    if write:
                        self.store.save_meeting_notes(db, write)
                writing = bool(getattr(self, 'notes_model', None) or has_model(self.config, wait=False))  # The Machine's own notes, next to any others
                if writing and not heard and not again:  # heard: the meeting's notes scan writes them once it is over (meeting_writer.due)
                    meeting_writer.start(db, event['id'], stamp)
                title = event['title'] or i18n.t('Meeting')
                event_id = event['id']
            else:
                account_id = self._wear_meeting_account(db)
                local_start = meeting_notes.stamp(started_at).astimezone(local_tz())
                piece = session_id
                listen = piece.startswith(LISTEN_PREFIX)
                title = i18n.t('Conversation ({})' if listen else 'Recorded meeting ({})', local_start.strftime('%b %d, %H:%M'))
                earlier = _earlier_piece(db, account_id, via, started_at) if listen else None
                again = False
                if earlier:  # the same conversation, after a pause or the watch's 10 minutes: one transcript and one note for it
                    row, meta = earlier
                    session_id, title = row['source_id'].split(':')[1], row['title']
                    again = piece in meta.get('pieces', [])
                    if not again:
                        offset = (meeting_notes.stamp(started_at) - meeting_notes.stamp(meta['start_at'])).total_seconds()
                        joined = f"{row['body']}\n\n{_join_transcript(merged, offset)}"[:meeting_notes.MAX_CHARS].rstrip()
                        meta.update(end_at=max(ended_at, meta['end_at']), added_at=stamp, pieces=[*meta.get('pieces', []), piece],
                                    duration_seconds=round(float(meta.get('duration_seconds') or 0)) + duration)
                    else:
                        joined = row['body']
                    transcript, started_at, ended_at, duration = joined, meta['start_at'], meta['end_at'], meta['duration_seconds']
                source_id = f'{via}:{session_id}:transcript'
                if not earlier:
                    meta = {'start_at': started_at, 'end_at': ended_at, 'duration_seconds': duration, 'format': 'markdown',
                            'field': 'transcript', 'added_by': 'owner', 'added_at': stamp, 'via': via, **({'pieces': [piece]} if listen else {})}
                if meeting_writer.VOICES.search(transcript):  # its speaker labels are the Machine's reading of voices
                    meta['speakers'] = 'voice'                # (machine/voice/voice_labels.py), not names anyone gave
                digest = hashlib.sha256(transcript.encode()).hexdigest()
                record = {'account_id': account_id, 'source_id': source_id, 'kind': meeting_notes.TRANSCRIPT,
                          'occurred_at': started_at, 'title': title, 'body': transcript, 'metadata': json.dumps(meta),
                          'content_hash': digest, 'ingested_at': stamp}
                row = db.execute('SELECT id,deleted FROM events WHERE account_id=? AND source_id=?', (account_id, source_id)).fetchone()
                gone = bool(row and row['deleted'])  # the owner deleted it: asked again, it stays deleted
                again = again or bool(row and not earlier)
                if not again:
                    self.store.save_meeting_notes(db, ('update', row['id'], record) if row else ('insert', record))
                event_id = None
                writing = bool(getattr(self, 'notes_model', None) or has_model(self.config, wait=False))
                # asked again: its notes are there or being written, unless a restart cut them off
                write_notes = writing and not gone and not (again and (session_id in self._wear_writing() or db.execute(
                    'SELECT 1 FROM events WHERE account_id=? AND source_id=?', (account_id, f'{via}:{session_id}:notes')).fetchone()))
        if event_id is not None and writing and not heard:
            self.meeting_write_kick()
        elif event_id is None and write_notes:
            self._wear_write_unmatched_async(session_id, account_id, title, started_at, ended_at, duration, transcript, via)
        if getattr(self, 'graph_dirty', None):
            self.graph_dirty.set()
        LOG.info('%s meeting finished matched=%s chars=%d writing=%s', via, bool(event_id), len(transcript), writing)
        return {'ok': True, 'matched': bool(event_id), 'event_id': event_id, 'title': notify.clip(title, TITLE_CHARS),
                'writing_notes': writing, 'chars': len(transcript)}

    def _wear_meeting_account(self, db):
        accounts = self.config.get('accounts', [])
        if not accounts:
            raise OwnerError('Connect a source first')
        calendars = [a['id'] for a in accounts if a.get('service') in CALENDAR_SERVICES]
        if calendars:
            return calendars[0]
        return owner_card_area(db, accounts)[0]

    def _wear_write_unmatched_async(self, session_id, account_id, title, started_at, ended_at, duration, transcript, via='wear'):
        def write():
            try:
                self._wear_write_unmatched(session_id, account_id, title, started_at, ended_at, duration, transcript, via)
            finally:
                self._wear_writing().discard(session_id)
        self._wear_writing().add(session_id)
        thread = threading.Thread(target=write, name='wear-meeting-notes', daemon=True)
        self._wear_notes_thread = thread
        thread.start()

    def wear_notes_left(self):
        """With the notes scan (meeting_notes_step): a recording without a calendar meeting whose notes a usage limit, a
        failed turn or a restart cut off gets them now, one at a time, NOTES_TRIES turns at most. Its transcript was saved
        at once. A Listen all day conversation too, also when only its first pieces are in its notes: as background
        work, within the budget. The session it writes, or None."""
        if self._wear_writing() or self.background_pause(owner=True):
            return None
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=meeting_writer.RECENT_DAYS)).isoformat()
        try:
            with self.store.connect() as db:
                rows = db.execute(f'SELECT t.id,t.account_id,t.source_id,t.title,t.body,t.occurred_at,t.metadata,n.id AS notes_id,n.deleted AS notes_gone,n.metadata AS notes_meta '
                                  "FROM events AS t LEFT JOIN events AS n ON n.account_id=t.account_id AND n.source_id=replace(t.source_id,':transcript',':notes') "
                                  f"WHERE t.account_id IN {table_names.ACCOUNTS} AND t.kind='meeting.transcript' AND t.deleted=0 AND t.occurred_at>=? "
                                  'ORDER BY t.occurred_at DESC LIMIT 200', (since,)).fetchall()
                for row in rows:
                    via, session_id = (row['source_id'].split(':') + [''])[:2]
                    listen, meta = session_id.startswith(LISTEN_PREFIX), json.loads(row['metadata'] or '{}')
                    ended = meta.get('end_at') or row['occurred_at']
                    behind = listen and not row['notes_gone'] and str(json.loads(row['notes_meta'] or '{}').get('end_at') or '') < ended
                    if (via in meeting_notes.OWN_RECORDINGS and (row['notes_id'] is None or behind)
                            and meeting_writer.misses(db, row['id'], len(row['body'])) < NOTES_TRIES
                            and not (listen and self.background_pause(job='meeting-notes'))):
                        break
                else:
                    return None
        except sqlite3.Error as error:
            LOG.warning('recordings without notes not looked for error=%s', type(error).__name__)
            return None
        self._wear_write_unmatched_async(session_id, row['account_id'], row['title'], row['occurred_at'], ended, meta.get('duration_seconds') or 0, row['body'], via)
        return session_id

    def _wear_missed(self, account_id, source_id, transcript, tries=1):
        with self.store.connect() as db:
            row = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account_id, source_id)).fetchone()
            if row:
                meeting_writer.missed(db, row['id'], len(transcript), now(), tries)

    def _wear_write_unmatched(self, session_id, account_id, title, started_at, ended_at, duration, transcript, via='wear'):
        stand_in = getattr(self, 'notes_model', None)
        run = (lambda prompt: stand_in(self.config, prompt)) if stand_in else self.meeting_write_model
        lang = locale_prefs.language_of(self.config)
        with self.store.connect() as db:  # the owner recorded it: a step nobody took is theirs (meeting_writer._recorder)
            meeting = {'title': title, 'start': started_at, 'attendees': [], 'recorded_by': owner_name.told(self.config, db),
                       'heard': session_id.startswith(LISTEN_PREFIX)}  # Listen all day: theirs only when clearly so
        meeting['voices'] = meeting['heard'] and bool(meeting_writer.VOICES.search(transcript))  # who said what, by voice
        meeting['name_it'] = meeting['heard'] and self._wear_richer()   # a short title in place of "Conversation (...)"
        minutes = max(1, round(duration / 60)) if duration else None
        pieces = meeting_writer.chunks(transcript)
        try:
            if len(pieces) > 1:
                notes_of = [meeting_writer.clean_notes(run(meeting_writer.part_prompt(meeting, minutes, p, i, len(pieces), lang)))[:meeting_writer.PART_CHARS * 2]
                            for i, p in enumerate(pieces, 1)]
                prompt = meeting_writer.notes_prompt(meeting, minutes, '\n\n'.join(f'### Part {i}\n{n}' for i, n in enumerate(notes_of, 1)), lang, True)
            else:
                prompt = meeting_writer.notes_prompt(meeting, minutes, transcript, lang)
            reply = run(prompt)
            notes = meeting_writer.written(reply)
        except Exception as error:  # noqa: BLE001 - transcript is already saved
            LOG.warning('wear unmatched meeting notes failed error=%s', type(error).__name__)
            if not self.background_pause(owner=True):   # a usage limit is waited out, it is no try (wear_notes_left)
                self._wear_missed(account_id, f'{via}:{session_id}:transcript', transcript)
            return
        if not notes:
            self._wear_missed(account_id, f'{via}:{session_id}:transcript', transcript, NOTES_TRIES)   # nothing in it to note
            return
        named = meeting['name_it'] and meeting_writer._line((meeting_writer._json(reply) or {}).get('title'), 60)
        if named:   # the notes keep the time they started at, as the plain title has it
            at = (meeting_notes.stamp(started_at) or meeting_notes.stamp(now())).astimezone(local_tz())
            title = f'{named} ({at.strftime("%b %d, %H:%M")})'
        stamp = now()
        source_id = f'{via}:{session_id}:notes'
        meta = {'start_at': started_at, 'end_at': ended_at, 'duration_seconds': duration, 'format': 'markdown',
                'field': 'notes', 'added_by': 'machine', 'added_at': stamp, 'written_from': 'transcript', 'via': via}
        record = {'account_id': account_id, 'source_id': source_id, 'kind': meeting_notes.NOTES,
                  'occurred_at': started_at, 'title': title, 'body': notes, 'metadata': json.dumps(meta),
                  'content_hash': hashlib.sha256(notes.encode()).hexdigest(), 'ingested_at': stamp}
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not db.execute('SELECT 1 FROM events WHERE account_id=? AND source_id=? AND deleted=0', (account_id, f'{via}:{session_id}:transcript')).fetchone():
                return  # deleted while they were being written
            row = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account_id, source_id)).fetchone()
            saved = self.store.save_meeting_notes(db, ('update', row['id'], record) if row else ('insert', record))
        if getattr(self, 'graph_dirty', None):
            self.graph_dirty.set()
        if session_id.startswith(LISTEN_PREFIX):  # heard in passing, not a recording the owner chose: kept quietly; only
            return                                # a real follow-up in it becomes a to-do, through the review
        at = (meeting_notes.stamp(started_at) or meeting_notes.stamp(stamp)).astimezone(local_tz()).strftime('%H:%M')
        self.wear_notes_ready(saved.get('notes_id'), i18n.t('Notes from your {} recording', at))

    def wear_notes_ready(self, notes_id, title):
        """A watch recording's notes are written: where to find them. An open to-do from the same meeting
        (meeting_mail.same_meeting_cards) takes them quietly as its evidence (meeting_mail.joins_quietly); else a to-do
        `title` whose source opens them, their summary as its body, on the list now since the owner just recorded it.
        Its phone notification, which the watch shows too, says Notes ready (push.notes_ready). The follow-ups are the
        review's, as for any meeting's notes. Never raises: the notes are saved whatever happens here."""
        try:
            with self.store.connect() as db:
                row = db.execute('SELECT account_id,body FROM events WHERE id=? AND deleted=0', (notes_id,)).fetchone()
                same = meeting_mail.same_meeting_cards(db, [notes_id], limit=1) if row else []
                card = same and db.execute('SELECT id,dedupe_key,title,body FROM suggestions WHERE id=?', (same[0]['id'],)).fetchone()
            if not row:
                return None
            if card:
                self.store.suggest(card['dedupe_key'], card['title'], card['body'], [notes_id], card_id=card['id'], match=True)
                return card['id']
            # work=False: only a new to-do's delivery reads it, and the owner just recorded this, so no hold for a work day
            return self.store.suggest(meeting_writer.READY_KEY + str(notes_id), notify.clip(title, 90), meeting_writer.summary(row['body']),
                                      [notes_id], work=False, owner_step=True)['id']
        except Exception as error:  # noqa: BLE001 - the notes are saved; only the pointer to them is missing
            LOG.warning('wear notes to-do not made error=%s', type(error).__name__)
            return None
