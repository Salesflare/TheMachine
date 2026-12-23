"""What a Do it's start is given, sooner (machine/app/preparation.py full_start):

- side by side: the parts that need nothing of each other (what was learned, related messages, notes, email files, the
  Fleet's lines, the owner's voice) are read at the same time. They mostly wait, for the disk and the embedding server.
  Two at once on a Machine with up to four cores, four on a larger one: the same reads, never more of them.
- ready: the slow ones are read when the owner opens a to-do that has a Do it (its chat, a pointer or finger on the
  button; on a larger Machine also the first few on screen), one to-do at a time, after any search someone waits on.
  Reads only: no model call, and nothing at all while nobody has the dashboard open.

A part read ahead is used only while it is still true: READY_SECONDS at most, the to-do, the owner's latest note on it,
what was learned and the connected accounts unchanged, and every message in it still there in the same version (so a
delete or an exclusion always wins). Else it is read again. What came in since is not in these parts: the start's own
newer messages are always read at the press. In memory only.

The search in email files is the one a start doesn't wait for: on a large mailbox it took longer than all the rest. Once
the other parts are in it gets FILES_WAIT more, then the start goes without it and says so (FILES_LATE)."""
import collections
import concurrent.futures
import functools
import hashlib
import json
import os
import queue
import sqlite3
import threading
import time

import github_route
from machine.search import embeddings
from machine.learning import memory_use
from machine.app.recall import recall
from machine.sources.connectors import calendar_prompt, doc_write_prompt
from machine.config import LOG
from machine import todo_states
from machine.owner_error import OwnerError
from machine.timing import round_connections

SIDE_BY_SIDE = ('rules', 'facts', 'retained', 'related', 'notes', 'files')  # and the Fleet's lines, read fresh each time
READY = SIDE_BY_SIDE
NOTED = frozenset(('rules', 'facts', 'retained'))  # picked by the owner's latest words on the to-do too: read again after new ones
FILES_WAIT = 1.5       # seconds a start still waits for the search in email files, once it has the rest
FILES_LATE = ('\n\nThe files attached to email were not searched for this start. When one may hold what you need, find its email with '
              'events (a query) and read the file with mail_attachment.')
READY_SECONDS = 600
JOIN_WAIT = 3.0        # seconds a start waits for a part that was being read ahead already: that one lets searches go first
READY_KEPT = 12        # to-dos kept ready at once
LISTED_CORES = 5       # from this many cores on, also what is only on screen


def workers(cores=None):
    return 2 if (cores or os.cpu_count() or 1) <= 4 else 4


class FilesLate(Exception):
    """The search in email files took too long for the start."""


class PrepContextApp:
    ACTIONS = {'todo_ready': 'todo_ready_action'}
    ready_ahead = False  # set by App.serve: only the running service reads ahead

    # The start

    def start_memory(self, suggestion_id, budget, pool):
        """The memory a start reads (recall, purpose preparation), its slow parts under way already: ready ones as they
        were read, the others in `pool`."""
        memory = recall(self, 'preparation', {'todo': suggestion_id}, budget)
        doing = self.ready_doing(suggestion_id)  # first: a part that ends in between is then in both, not in neither
        kept = self.ready_parts(suggestion_id)
        for block in SIDE_BY_SIDE + (('team',) if getattr(self, 'fleet', None) else ()):
            if block in kept:
                memory.ahead(block, lambda part=kept[block]: part)
            else:
                part = pool.submit(self._joined, doing[block], memory, block) if block in doing else pool.submit(self._read_part, memory, block)
                memory.ahead(block, functools.partial(self._files_in_time, part) if block == 'files' else part.result)
        return memory

    @staticmethod
    def _read_part(memory, block):
        # its reads share one connection (opening one reads the whole schema), and it has its own share of the wait for
        # the embedding server
        with round_connections(), embeddings.preparing():
            return memory.pick(block)

    @classmethod
    def _joined(cls, part, memory, block):
        """The part being read ahead when the press came, or read here after all when that failed or takes long."""
        try:
            found = part.result(JOIN_WAIT)
        except concurrent.futures.TimeoutError:
            found = None
        return found if found is not None else cls._read_part(memory, block)

    @staticmethod
    def _files_in_time(part):
        """What the search in email files found, or FilesLate when it isn't done in time."""
        try:
            return part.result(FILES_WAIT)
        except concurrent.futures.TimeoutError:
            part.cancel()  # not begun: never. One that runs ends by itself, and nobody waits for it (side_by_side)
            raise FilesLate from None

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
