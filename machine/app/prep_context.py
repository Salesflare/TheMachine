"""What a Do it's start is given, sooner (machine/app/preparation.py full_start):

- side by side: the parts that need nothing of each other (what was learned, related messages, notes, email files, the
  Fleet's lines, the owner's voice) are read at the same time. They mostly wait, for the disk and the embedding server.
  Two at once on a Machine with up to four cores, four on a larger one, all six from eight: the same reads, never more of them.
- the to-do's messages, what came after them and the days they name (start_words) are read beside those, in one thread.
- ready: the slow ones are read when the owner opens a to-do that has a Do it (its chat, a pointer or finger on the
  button; on a larger Machine also the first few on screen), one to-do at a time, after any search someone waits on.
  Reads only: no model call, and nothing at all while nobody has the dashboard open.

A part read ahead is used only while it is still true: READY_SECONDS at most, the to-do, the owner's latest note on it,
what was learned and the connected accounts unchanged, and every message in it still there in the same version (so a
delete or an exclusion always wins). Else it is read again. What came in since is not in these parts: the start's own
newer messages are always read at the press. In memory only.

Two searches a start doesn't wait for, as on a large mailbox they took longer than all the rest: the one in email files and
the related messages. Once the other parts are in they get half a second more (start_message.LATE_WAIT, for both and the
first memory search together), then the start goes without them and says so, and what they find comes with the run's next read (late_parts)."""
import collections
import concurrent.futures
import datetime as dt
import functools
import hashlib
import json
import os
import queue
import sqlite3
import threading
import time

from machine.sending import github_route
from machine.search import embeddings
from machine.learning import memory_use
from machine.app import days_ahead, prep_reads, start_lookups, start_message
from machine.app.recall import recall
from machine.sources.connectors import calendar_prompt, doc_write_prompt
from machine.config import LOG
from machine import todo_states
from machine.owner_error import OwnerError
from machine.timing import round_connections
from timeutil import local_tz, now

SIDE_BY_SIDE = ('rules', 'facts', 'retained', 'related', 'notes', 'files')  # and the Fleet's lines, read fresh each time
READY = SIDE_BY_SIDE
NOTED = frozenset(('rules', 'facts', 'retained'))  # picked by the owner's latest words on the to-do too: read again after new ones
FILES_ONE_TURN = 1.0   # and more for a turn that has no read after its start (one_turn.py)
FILES_LATE = ('\n\nThe files attached to email are still being searched. What bears on this comes with your next read (email_files). When one may hold '
              'what you need and it isn\'t in there, find its email with events (a query) and read the file with mail_attachment.')
RELATED_LATE = ('\n\nMessages that may be related are still being looked up. That list comes with your next read (possibly_related).')
LATE_READS = frozenset(('status', 'events', 'related', 'read_around', 'filter_messages', 'graph', 'preparation_history', 'slack_read', 'mail_attachment', 'meeting_notes'))
LATE_AS = {'related': 'possibly_related', 'files': 'email_files'}  # what they are called in that read's answer
LATE_KEPT = 20         # runs whose list may still come
READY_SECONDS = 600
JOIN_WAIT = 3.0        # seconds a start waits for a part that was being read ahead already: that one lets searches go first
READY_KEPT = 12        # to-dos kept ready at once
LISTED_CORES = 5       # from this many cores on, also what is only on screen


def workers(cores=None):
    cores = cores or os.cpu_count() or 1
    return 2 if cores <= 4 else 4 if cores < 8 else 6


class FilesLate(Exception):
    """The search in email files took too long for the start."""


class RelatedLate(Exception):
    """The list of messages that may be related took too long for the start."""


LATE = {'files': FilesLate, 'related': RelatedLate}  # the parts a start can go without


class Read:
    """How one part of a start was read, for the service log: seconds, and what it waited on. Never what it holds."""

    def __init__(self, how=''):
        self.how, self.asked, self.took = how, time.monotonic(), None
        self.queued = self.joined = self.embedding = 0.0
        self.failed = ()

    def said(self):
        """`3.2/embedding:3.0/busy`: read in 3.2 s from when it was asked for, 3.0 of it waiting for a vector that never came. `ahead`: read
        before the press. `join`: waited for the reading ahead. `queue`: for a free thread. `late`: the start went without it."""
        waits = ''.join(f'/{name}:{s:.1f}' for name, s in (('queue', self.queued), ('join', self.joined), ('embedding', self.embedding)) if s >= 0.1)
        return (self.how or ('late' if self.took is None else f'{self.took:.1f}')) + waits + ''.join('/' + f for f in sorted(set(self.failed)))


class PrepContextApp:
    ACTIONS = {'todo_ready': 'todo_ready_action'}
    ready_ahead = False  # set by App.serve: only the running service reads ahead

    # The start

    def start_memory(self, suggestion_id, budget, pool, start):
        """The memory a start reads (recall, purpose preparation), its slow parts under way already: ready ones as they
        were read, the others in `pool`."""
        memory = recall(self, 'preparation', {'todo': suggestion_id}, budget)
        doing = self.ready_doing(suggestion_id)  # first: a part that ends in between is then in both, not in neither
        kept = self.ready_parts(suggestion_id)
        for block in SIDE_BY_SIDE + (('team',) if getattr(self, 'fleet', None) else ()):
            if block in kept:
                memory.ahead(block, lambda part=kept[block]: part)
                start.reads[block] = Read('ahead')
            else:
                read = start.reads[block] = Read()
                part = pool.submit(self._joined, doing[block], memory, block, read) if block in doing else pool.submit(self._read_part, memory, block, read)
                memory.ahead(block, functools.partial(self._in_time, part, LATE[block], start.late) if block in LATE else part.result)
        return memory

    def start_words(self, job, start):
        """What a start says of the to-do's messages, reads that need each other, one after the other beside its other parts:
        {newer: what came after them, inline: (text, views) of its own with those (prep_reads.inline_block), own: how much of its own
        that is, days: the calendar on the days they name}. One that fails is left out, as if there were none."""
        sid, sources = job['suggestion_id'], start_lookups.on(self.config)
        out = {'newer': [], 'inline': ('', []), 'own': '-', 'days': ''}

        def newer():
            with self.store.connect() as db:
                row = db.execute('SELECT title,event_ids FROM suggestions WHERE id=?', (sid,)).fetchone()
                ids = json.loads(row['event_ids'] or '[]') if row else []
                # with the people its title names too, and the group DMs with them (handled_check.py)
                out['newer'] = self.handled_since(db, ids, self.handled_people(db, ids, row['title'] if row else ''))

        def inline():
            text, views = prep_reads.inline_block(self, sid, [r['id'] for r in out['newer']], part=True, sources=sources)
            out['own'] = prep_reads.own_held(self, sid, views, sources)
            out['inline'] = (text, views)

        def days():
            text, views = out['inline']
            if text and not job.get('finish'):
                out['days'] = days_ahead.lines(self, [v['id'] for v in views], self.lookup_side(sid), dt.datetime.fromisoformat(now()), local_tz())
        with round_connections():
            for part in (newer, inline, days):
                read = start.reads[part.__name__] = Read()  # each its own time in the service log
                try:
                    part()
                except Exception as error:  # noqa: BLE001 - a start without it beats no start
                    LOG.error('start %s error=%s', part.__name__, type(error).__name__)
                read.took = time.monotonic() - read.asked
        return out

    @staticmethod
    def _read_part(memory, block, read):
        # its reads share one connection (opening one reads the whole schema), and it has its own share of the wait for
        # the embedding server
        read.queued = time.monotonic() - read.asked - read.joined
        with round_connections(), embeddings.preparing(), embeddings.watched() as failed:
            try:
                return memory.pick(block)
            finally:
                read.embedding, read.failed, read.took = embeddings.preparing_took(), failed, time.monotonic() - read.asked

    @classmethod
    def _joined(cls, part, memory, block, read):
        """The part being read ahead when the press came, or read here after all when that failed or takes long."""
        begun = time.monotonic()
        try:
            found = part.result(JOIN_WAIT)
        except concurrent.futures.TimeoutError:
            found = None
        read.joined = time.monotonic() - begun
        if found is None:
            return cls._read_part(memory, block, read)
        read.took = time.monotonic() - read.asked
        return found

    @staticmethod
    def _in_time(part, late, wait):
        """What the part found, or `late` (FilesLate, RelatedLate) when it isn't there within what the start still waits (OneWait)."""
        try:
            return wait.result(part)
        except concurrent.futures.TimeoutError:
            error = late()
            error.part = part
            raise error from None

    def related_later(self, job, start, late):
        """The start goes without its related list; the list goes to the run's next read (late_parts)."""
        self._later(job, start, 'related', late.part)
        start.add('related_late', RELATED_LATE, start_message.RELATED)

    def files_later(self, job, start, late):
        """The same for what is found in email files."""
        self._later(job, start, 'files', late.part)
        start.add('files_late', FILES_LATE, start_message.RELATED)

    def _later(self, job, start, name, part):
        kept = self.__dict__.setdefault('_parts_late', collections.OrderedDict())
        kept.setdefault(job['job_id'], {'side': start.side, 'todo': job['suggestion_id'], 'parts': {}})['parts'][name] = part
        while len(kept) > LATE_KEPT:
            kept.popitem(last=False)

    def files_now(self, job, start):
        """For a turn that has no read after its start: the files get a little longer, and are in it when they came."""
        late = (self.__dict__.get('_parts_late') or {}).get(job['job_id'])
        if not late or 'files' not in late['parts']:
            return False
        try:
            text, items = late['parts']['files'].result(FILES_ONE_TURN)
        except Exception:  # noqa: BLE001 - too slow or failed: the turn goes without, as its start says
            return False
        if len(text) > start.room():
            return False  # a full run still gets it with a read
        late['parts'].pop('files', None)
        start.blocks = [b for b in start.blocks if b[0] != 'files_late']
        if text:
            start.add('files', text, start_message.RELATED)
            self.related_used(items, job['job_id'], late['todo'])
        return True

    def related_now(self, job, start):
        """For a turn that has no read after its start (one_turn.py): the list is waited for after all. None when it isn't late,
        True when it came and is in the start, False when it didn't: the full run goes, and gets it with a read."""
        late = (self.__dict__.get('_parts_late') or {}).get(job['job_id'])
        if not late or 'related' not in late['parts']:
            return None
        try:
            text, items = late['parts']['related'].result(JOIN_WAIT)
        except Exception as error:  # noqa: BLE001 - as at the start: a failed list never stops the run
            LOG.info('late related list not given error=%s', type(error).__name__)
            return False
        late['parts'].pop('related', None)
        start.blocks = [b for b in start.blocks if b[0] != 'related_late']
        if text and len(text) <= start.room():
            start.add('related', text, start_message.RELATED)
            self.related_used(items, job['job_id'], late['todo'])
        return True

    def related_used(self, items, run, todo):
        memory_use.record(self.store, 'preparation', [[i.kind, i.row_id, i.how, i.score, len(i.text), 1 if i.used else 0] for i in items], run, todo)

    def late_parts(self, name, args, result):
        """A run's read: with what its start went without (the related list, email files), each once it is there and while
        the to-do is still where it was."""
        run, kept = args.get('_prep_run') or args.get('job_id'), self.__dict__.get('_parts_late') or {}
        late = kept.get(run) if name in LATE_READS and isinstance(result, dict) else None
        for part in [n for n in LATE_AS if late and n in late['parts'] and late['parts'][n].done()]:
            try:
                text, items = late['parts'].pop(part).result()
                with self.store.connect() as db:
                    moved = self.lookup_area(db, late['todo']) != late['side']
            except Exception as error:  # noqa: BLE001 - the read's own answer stands
                LOG.info('late %s not given error=%s', part, type(error).__name__)
                continue
            if text and not moved:
                self.related_used(items, run, late['todo'])
                result = {**result, LATE_AS[part]: text.strip()}
        if late and not late['parts']:
            kept.pop(run, None)
        return result

    # Ready before the press

    def todo_ready_action(self, name, args, owner_dashboard=False):
        """The page has these to-dos open (opened) or on screen: what their Do it needs is read ahead."""
        if not owner_dashboard:
            raise OwnerError('Open the dashboard for this')
        ids = [i for i in args.get('ids') or () if isinstance(i, str) and len(i) == 16][:3]
        if args.get('opened') is True or (os.cpu_count() or 1) >= LISTED_CORES:
            self.ready_soon(ids)
        return {'ok': True}

    def _ready(self):
        found = self.__dict__.get('_prep_ready')
        if found is None:
            found = self.__dict__.setdefault('_prep_ready', {'lock': threading.Lock(), 'queue': queue.SimpleQueue(), 'asked': set(),
                                                             'kept': collections.OrderedDict(), 'thread': None})
        return found

    def ready_soon(self, ids):
        if not self.ready_ahead:
            return
        ready = self._ready()
        with ready['lock']:
            for sid in ids:
                if sid not in ready['asked']:
                    ready['asked'].add(sid)
                    ready['queue'].put(sid)
            if ready['asked'] and (ready['thread'] is None or not ready['thread'].is_alive()):
                ready['thread'] = threading.Thread(target=self._ready_run, name='todo-ready', daemon=True)
                ready['thread'].start()

    def _ready_run(self):
        ready = self._ready()
        while True:
            try:
                sid = ready['queue'].get(timeout=30)
            except queue.Empty:
                with ready['lock']:
                    if ready['queue'].empty():
                        ready['thread'] = None
                        return
                continue
            try:
                self.make_ready(sid)
            except Exception as error:  # noqa: BLE001 - the press reads it then, as before
                LOG.info('to-do not ready ahead error=%s', type(error).__name__)
            finally:
                with ready['lock']:
                    ready['asked'].discard(sid)

    def make_ready(self, suggestion_id):
        """Read the slow parts of this to-do's start now, one after the other, unless they are ready already."""
        programs = threading.Thread(target=self.programs_ready, name='todo-programs', daemon=True)
        programs.start()  # beside the parts: they mostly wait for a program
        beside(self.draft_language, suggestion_id)  # asks a small model once about notes and rules nobody asked it of yet (draft_language.py)
        try:
            return self._make_ready(suggestion_id)
        finally:
            programs.join(READY_SECONDS)

    def _make_ready(self, suggestion_id):
        key, kept = self.ready_key(suggestion_id), self.ready_parts(suggestion_id)
        if not key or len(kept) == len(READY):
            return False
        ready, entry = self._ready(), {'key': key, 'note': self.ready_note(suggestion_id), 'at': time.monotonic(), 'parts': {}, 'doing': {}, 'pressed': False, 'style': None}
        with ready['lock']:
            ready['kept'][suggestion_id] = entry
            ready['kept'].move_to_end(suggestion_id)
            while len(ready['kept']) > READY_KEPT:
                ready['kept'].popitem(last=False)
        memory = recall(self, 'preparation', {'todo': suggestion_id})
        with round_connections(), embeddings.background():  # any search someone waits on goes first
            for block in READY:
                if getattr(self, 'stop', None) and self.stop.is_set():
                    break
                part = concurrent.futures.Future()
                with ready['lock']:
                    if entry['pressed']:  # its Do it reads the rest itself, side by side
                        break
                    entry['doing'] = {block: part}
                found = None
                try:
                    with embeddings.watched() as failures:
                        out, items = memory.pick(block)
                    if not failures:  # else the embedding server was down or busy: found by words only, so read again at the press
                        found = out, items
                        entry['parts'][block] = (out, items, self.message_versions(items))
                finally:
                    part.set_result(found)
            else:
                if not entry['pressed']:
                    stamp = self.style_stamp()
                    entry['style'] = (stamp, self.store.style_text(suggestion_id))
        return True

    def ready_doing(self, suggestion_id):
        """{block: its future} of the part being read ahead right now, for the press that came meanwhile. The ones after
        it are that press's own."""
        ready = self._ready()
        with ready['lock']:
            entry = ready['kept'].get(suggestion_id)
            if not entry:
                return {}
            entry['pressed'], doing = True, dict(entry['doing'])
        try:
            if not doing or entry['key'] != self.ready_key(suggestion_id):
                return {}
            return {b: part for b, part in doing.items() if b not in NOTED or entry['note'] == self.ready_note(suggestion_id)}
        except (sqlite3.Error, ValueError):
            return {}

    def ready_style(self, suggestion_id):
        """How the owner writes on this to-do's channel, read ahead; None when it wasn't or a voice or an edit is newer."""
        ready = self._ready()
        with ready['lock']:
            entry = ready['kept'].get(suggestion_id)
            style = entry and entry['style']
        if not style or time.monotonic() - entry['at'] > READY_SECONDS or entry['key'] != self.ready_key(suggestion_id):
            return None
        return style[1] if style[0] == self.style_stamp() else None

    def style_stamp(self):
        with self.store.connect() as db:
            return repr([[v['channel'], v['text']] for v in self.store.voices(db)]), db.execute('SELECT count(*),max(rowid) FROM draft_edits').fetchone()[:]

    def programs_ready(self):
        """What every start says that programs answer (GitHub, docs, calendars) or a month of calls does (tool servers):
        asked as the service starts and as a to-do is opened, also when its own parts are ready already, so the press finds an answer."""
        for ask in (lambda: github_route.access(self.config, told=True), lambda: doc_write_prompt(self.config), lambda: calendar_prompt(self.config), self.servers_ready):
            try:
                ask()
            except Exception as error:  # noqa: BLE001 - the start asks itself then
                LOG.info('start answer not ready error=%s', type(error).__name__)

    def ready_parts(self, suggestion_id):
        """{block: (text, its items)} of what was read ahead for this to-do and is still true."""
        ready = self._ready()
        with ready['lock']:
            entry = ready['kept'].get(suggestion_id)
            parts = dict(entry['parts']) if entry else {}
        if not parts:
            return {}
        try:
            if time.monotonic() - entry['at'] > READY_SECONDS or entry['key'] != self.ready_key(suggestion_id):
                with ready['lock']:
                    if ready['kept'].get(suggestion_id) is entry:
                        del ready['kept'][suggestion_id]
                return {}
            same = entry['note'] == self.ready_note(suggestion_id)
            return {block: (out, list(items)) for block, (out, items, seen) in parts.items() if (same or block not in NOTED) and self.message_versions(items) == seen}
        except (sqlite3.Error, ValueError, KeyError):
            return {}

    def message_versions(self, items):
        """[(event id, version)] of the messages these items name that are there now."""
        ids = sorted({int(i.row_id) for i in items if i.kind == 'signal' and str(i.row_id).isdigit()})
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute('SELECT id,version FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY id',
                                                 (json.dumps(ids),))] if ids else []

    def ready_key(self, suggestion_id):
        """What the parts read ahead rest on, as a digest; None for a to-do no Do it can start on now."""
        with self.store.connect() as db:
            card = db.execute(f'SELECT title,body,account_ids,area,event_ids FROM suggestions WHERE id=? AND status NOT IN {todo_states.sql(todo_states.CLOSED)}',
                              (suggestion_id,)).fetchone()
            if not card:
                return None
            learned = hashlib.sha256()
            for row in db.execute('SELECT * FROM facts ORDER BY id'):
                learned.update(repr([row[k] for k in row.keys() if k != 'used_at']).encode())
        accounts = [[a.get('id'), a.get('service'), a.get('boundary')] for a in self.config.get('accounts') or ()]
        return hashlib.sha256(repr([list(card), learned.hexdigest(), accounts, self.store.exclusions]).encode()).hexdigest()

    def ready_note(self, suggestion_id):
        """The owner's latest words on the to-do, by id."""
        with self.store.connect() as db:
            row = db.execute("SELECT id FROM decisions WHERE suggestion_id=? AND feedback!='' ORDER BY created_at DESC LIMIT 1", (suggestion_id,)).fetchone()
        return row and row[0]


def beside(ask, *args):
    """Asked in a thread of its own while the start is put together; a future."""
    part = concurrent.futures.Future()

    def run():
        try:
            part.set_result(ask(*args))
        except BaseException as error:  # noqa: BLE001 - raised where it is needed
            part.set_exception(error)
    threading.Thread(target=run, name='start-beside', daemon=True).start()
    return part


def side_by_side(build):
    """A start's builder with a pool for its parts (`pool`), gone when the start is put together."""
    @functools.wraps(build)
    def run(self, *args):
        pool = concurrent.futures.ThreadPoolExecutor(workers(), thread_name_prefix='start-part')
        try:
            return build(self, *args, pool)
        finally:
            pool.shutdown(wait=False, cancel_futures=True)
    return run
