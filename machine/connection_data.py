"""Delete data: what one connection brought in goes, asked by the owner on Connections: for one that is disconnected, or as
the second choice when disconnecting. Disconnect alone keeps everything.

What goes: its messages, with the search entries, promises, details and Graph entries that rest on them; the to-dos made only
from it, with their drafts, files and Do it runs, and what was learned on those; its sync state; and for WhatsApp, Telegram
and Signal the chats kept outside the database (forget_chats). What stays:
- a to-do that also rests on another connection, or that the owner wrote themselves: it loses the messages from this one, and the text,
  draft and results written with them (cards.data_gone, result_files.todos_gone); its title, the files added to it and the very draft the owner
  changed or approved stay;
- a fact that a message or decision which stays says too, or that the owner kept on Learning (facts.leave; the Graph is worked out again from what is left);
- what a Work Fleet was allowed: only leaving one ends that (machine/work_removal.py);
- everything at the service itself: nothing here calls it.

How: the disconnect first, then a note of that press (ask; machine/store/connections_left.py NOTE, next to the database, private), then a worker (machine/app/connection_data.py) runs `run` a step at a
time: the safety copy (work_removal.backup, removed after BACKUP_DAYS), the to-dos a few at a time, the messages a few
hundred at a time, then what is left under the account's id. Each step is one short transaction that takes a message with
everything tied to it, so a stop between two leaves whole records only, and the next start goes on from what is left. A
step that took long is followed by a smaller one, and a pause as long as itself lets every other writer in.

The backup's journal says it too (nightly_backup.note_data_gone), so a restore of an older snapshot takes it out again."""
from __future__ import annotations

import contextlib
import json
import logging
import os
import secrets
import shutil
import threading
import time
from pathlib import Path

import deletion_reach
import timeutil
from machine import change_log, stamps, work_removal
from machine.config import WORKSPACE
from machine.fleet import left_accounts
from machine.knowledge import note_pages
from machine.runs import experience, quotes_left, result_files
from machine.search import result_search
from machine.store import cards as card_store, entities, events as event_store, facts as fact_store, kinds_held
from machine.store.connections_left import NOTE, OWN, folder as _folder, items
from machine.todos import task_sync

LAYER = 4  # one connection's data leaves this Machine, asked by the owner

LOG = logging.getLogger('personal-assistant')
SPARE = 500_000_000            # bytes the disk keeps free next to the safety copy
CARDS = 10                     # to-dos in one transaction
CHUNK = 20_000                 # messages one note of quotes covers (machine/runs/quotes_left.py): matching reads every kept tool call
FIRST, MOST = 50, 400          # messages in one transaction: to begin with, and at most
HOLD = 0.15                    # seconds a transaction should hold the database: longer, and the next takes fewer
_FILE = threading.Lock()


class NoRoom(ValueError):
    """The disk has no room for the safety copy."""


# --- the note ----------------------------------------------------------------------------------------------------------

def _save(config, found):
    import onboarding  # noqa: PLC0415
    path = _folder(config) / NOTE
    if not found:
        path.unlink(missing_ok=True)
        return
    onboarding.write_private(path, json.dumps(found))
    with path.open('rb') as handle:  # it must survive a power cut: the account leaves config.json next
        os.fsync(handle.fileno())


def change(config, item_id, **values):
    """This item with these values; None drops it."""
    with _FILE:
        found = items(config)
        if values.get('state', '') is None:
            found = [i for i in found if i['id'] != item_id]
        else:
            found = [{**i, **values} if i['id'] == item_id else i for i in found]
        _save(config, found)


def ask(config_path, config, accounts, card, before=None):
    """The note of one press, once its own disconnect is done and never earlier: a press that did not come to it (refused, a closed
    page, a restart) leaves nothing a later disconnect could set off. before: config.json as it was, for the safety copy. The
    ids stay taken from here on, so whoever connects again gets another one. None, and nothing goes, when one of them is
    connected (again) by now. The caller holds connect_lock."""
    import onboarding  # noqa: PLC0415
    saved, now = onboarding.load(config_path), timeutil.stamp()
    item = {'id': secrets.token_hex(8), 'accounts': [a['id'] for a in accounts], 'asked': now, 'at': now, 'state': 'waiting',
            'stores': [{k: a[k] for k in ('id', 'service', 'store')} for a in accounts if a.get('store') and a.get('service')], 'card': card}
    if connected(saved, item):
        return None
    folder = work_removal.backup_folder(config)
    onboarding.write_private(folder / 'config.json', before or Path(config_path).read_text())
    item['copy'] = folder.name
    with _FILE:
        _save(config, [i for i in items(config) if not set(i['accounts']) & set(item['accounts'])] + [item])
    taken(config_path, config, item['accounts'])
    return item


def drop(config_path, config, item):
    """Connected again before anything went: it all stays."""
    change(config, item['id'], state=None)
    taken(config_path, config, item['accounts'], keep=False)
    shutil.rmtree(_folder(config) / work_removal.BACKUPS / item['copy'], ignore_errors=True)


def taken(config_path, config, ids, keep=True):
    """Their notes leave config.json. keep: only the ids stay, so an account connected meanwhile never gets one (left_accounts.settle)."""
    import onboarding  # noqa: PLC0415
    saved = onboarding.load(config_path)
    for one in (saved, config):
        left_accounts.drop(one, ids)
        if keep:
            left_accounts.take(one, ids)
    onboarding.save(config_path, saved, by='admin')


def room(config):
    """NoRoom when the safety copy doesn't fit."""
    path = Path(config['database']).expanduser()
    size = sum(p.stat().st_size for p in (path, path.with_name(path.name + '-wal')) if p.is_file())
    if shutil.disk_usage(path.parent).free < size + SPARE:
        raise NoRoom


def todos(db, account_ids):
    """(going, staying): the to-dos made only from these accounts, and those that rest on them and on something else too."""
    gone, seen, placed = set(account_ids), {}, {}
    tasks = {task_sync.kind_of(s) for s in task_sync.SERVICES}  # a task app's task is evidence of the to-do it was made as, never a source
    # the to-dos' side table first: they are few, the messages many
    for sid, account, kind in db.execute('SELECT r.suggestion_id,e.account_id,e.kind FROM ref_suggestion_events r CROSS JOIN events e ON e.id=r.ref '
                                         'JOIN suggestions s ON s.id=r.suggestion_id'):
        if kind not in tasks or account in gone:
            seen.setdefault(sid, set()).add(None if kind in OWN else account)
    for sid, account in db.execute('SELECT r.suggestion_id,r.ref FROM ref_suggestion_accounts r JOIN suggestions s ON s.id=r.suggestion_id'):
        placed.setdefault(sid, set()).add(account)
    going, staying = set(), set()
    for sid in {*seen, *placed}:
        sources = seen.get(sid, set())
        if sources & gone:
            (going if sources <= gone else staying).add(sid)
        elif not sources and placed[sid] <= gone:
            going.add(sid)
    return going, staying


def _rows_of(db, sql, ids):
    out = []
    for start in range(0, len(ids), 500):
        out += db.execute(sql, (json.dumps(ids[start:start + 500]),)).fetchall()
    return out


def counts(db, account_ids):
    """What Delete data would take and leave, for its question: {messages, todos, kept, learned}."""
    messages = sum(db.execute('SELECT count(*) FROM events WHERE account_id=? AND deleted=0 AND kind NOT IN (SELECT value FROM json_each(?))',
                              (a, json.dumps(OWN))).fetchone()[0] for a in account_ids)
    going, staying = todos(db, account_ids)
    learned = [r[0] for r in _rows_of(db, 'SELECT id FROM facts WHERE removed_at IS NULL AND suggestion_id IN (SELECT value FROM json_each(?))', sorted(going))]
    decided = {r[0] for r in _rows_of(db, 'SELECT id FROM decisions WHERE suggestion_id IN (SELECT value FROM json_each(?))', sorted(going))}
    noted = fact_store.from_messages(db)
    theirs = {r[0] for r in _rows_of(db, 'SELECT id,account_id FROM events WHERE id IN (SELECT value FROM json_each(?))', sorted({event for _, event in noted}))
              if r[1] in account_ids}
    learned = {*learned, *(r[0] for r in _rows_of(db, 'SELECT id FROM facts WHERE removed_at IS NULL AND id IN (SELECT value FROM json_each(?))',
                                                  [fact for fact, event in noted if event in theirs]))}
    return {'messages': messages, 'todos': len(going), 'kept': len(staying), 'learned': len(learned) - len(fact_store.said_elsewhere(db, learned, going, decided, account_ids))}


# --- the steps ---------------------------------------------------------------------------------------------------------

class Stopped(Exception):
    """The service stops: the note is there, the next start goes on."""


def _pause(stop, seconds):
    if stop is not None and stop.wait(seconds):
        raise Stopped
    if stop is None:
        time.sleep(min(seconds, 0.001))


def _step(store, stop, work):
    """One write transaction, and a pause as long as it took. Returns (what work returned, the seconds it held the database)."""
    with store.connect() as db:
        db.execute('PRAGMA secure_delete=ON')  # nothing deleted stays readable in a free page
        db.execute('BEGIN IMMEDIATE')
        began = time.monotonic()
        out = work(db)
        db.execute('COMMIT')
        took = time.monotonic() - began
    _pause(stop, max(0.01, min(took, 2)))
    return out, took


def _forget(db, facts, todos, decisions, accounts, before):
    """Of these facts, the ones nothing that stays says go."""
    facts -= fact_store.leave(db, facts, todos, decisions, accounts, before)
    if facts:
        experience.forget_facts(db, facts)
        deletion_reach.gone(db, 'fact', facts)


def _cards(db, cards, accounts, before):
    """These to-dos with all that hangs on them. Returns (files to drop, their jobs, their result files)."""
    cards = list(cards)
    tables = work_removal.tables_of(db)
    held = work_removal._file_rows(db, tables)
    decided = {r[0] for r in _rows_of(db, 'SELECT id FROM decisions WHERE suggestion_id IN (SELECT value FROM json_each(?))', cards)}
    facts, jobs = work_removal._learned(db, tables, cards, decided), experience.jobs(db, cards)
    results = result_files.todos_gone(db, cards)
    _forget(db, facts, cards, decided, accounts, before)
    experience.forget_jobs(db, jobs)
    change_log.forget(db, change_log.nodes('suggestions', cards))
    for kind, values in (('decision', decided), ('todo', cards), ('job', jobs)):
        deletion_reach.gone(db, kind, values)
    work_removal.drop_cards(db, cards)
    return {t: ids - work_removal._file_rows(db, tables).get(t, set()) for t, ids in held.items()}, jobs, results


def _due(db, account, before, after):
    """The next messages to go, by id after this one, so no read starts over. before: only what came in until then (a restore: what
    was read again since stays)."""
    return [r[0] for r in db.execute('SELECT id FROM events WHERE id>? AND +account_id=? AND kind NOT IN (SELECT value FROM json_each(?)) AND ingested_at<=? '
                                     'ORDER BY id LIMIT ?', (after, account, json.dumps(OWN), before, CHUNK))]


def _messages(store, accounts, account, before, stop, progress, results):
    """This account's messages, with everything tied to them, a few hundred at a time. results(db, to-dos): takes the results of
    to-dos that lose some, and returns what removes their files once that committed."""
    size, last = FIRST, 0
    noted, newest = {}, 0  # the facts taken from a message, by message
    while True:
        with store.connect() as db:
            chunk = _due(db, account, before, last)
            found = experience.messages(db, chunk)  # what ties the kept tool calls to them, read while they are there
            tied = experience.ties(db, found)
        if not chunk:
            return
        note, _ = _step(store, stop, lambda db: quotes_left.keep(db, found, tied))
        last, at = chunk[-1], 0
        while at < len(chunk):
            def batch(db, ids=chunk[at:at + size]):
                nonlocal newest
                for newest, event in fact_store.from_messages(db, newest):
                    noted.setdefault(event, set()).add(newest)
                _forget(db, {fact for i in ids for fact in noted.get(i, ())}, (), (), accounts, before)
                result_search.events_gone(db, ids)  # by the to-dos' links to them, which go next
                staying = event_store.off_todos(db, ids, account)
                drop = results(db, staying)
                for sid in staying:
                    card_store.data_gone(db, sid)
                note_pages.messages_gone(db, ids)
                sources = [r[0] for r in _rows_of(db, 'SELECT source_id FROM events WHERE id IN (SELECT value FROM json_each(?))', ids)]
                store.exclude_sources(db, account, sources, reason='disconnected', later=[])
                return len(ids), drop
            (count, drop), took = _step(store, stop, batch)
            drop()
            at += count
            progress(count)
            size = max(10, min(MOST, size * 2, int(size * HOLD / max(took, 0.001))))
        quotes_left.settle(store, note, found, tied)


def _rest(db, config, account_ids):
    """What is left under the accounts' ids: sync state, marks, and what named only the account."""
    tables, gone = work_removal.tables_of(db), set(account_ids)
    held = work_removal._file_rows(db, tables)
    entities.leaving(db, (), config, timeutil.stamp(), gone)  # a permanent id someone known elsewhere too gets back at the next build
    deletion_reach.gone(db, 'account', gone)
    change_log.prune(db)
    stamps.removed(db)  # a Graph build that read them before this never publishes them back
    return {t: ids - work_removal._file_rows(db, tables).get(t, set()) for t, ids in held.items()}


def _files_left(store, config, noted):
    """Files a stop left behind after their rows went: `noted` (delete's keep) was written in that very transaction, so rows that are
    still there mean it never happened, and their files stay."""
    with store.connect() as db:
        there = {t: {str(k) for k in ids} for t, ids in work_removal._file_rows(db, work_removal.tables_of(db)).items()}
        undone = _rows_of(db, 'SELECT id FROM suggestions WHERE id IN (SELECT value FROM json_each(?))', noted.get('todos') or [])
    rows = {t: [k for k in ids if str(k) not in there.get(t, ())] for t, ids in (noted.get('rows') or {}).items()}
    work_removal._drop_files(config, rows, () if undone else noted.get('jobs') or (), presses=False)
    if not undone:
        result_files.remove(WORKSPACE, noted.get('results') or ())


def delete(store, config, account_ids, before=None, stop=None, progress=lambda count: None, keep=lambda files: None, workspace=None):
    """The data of these accounts, step by step. before: only what came in until then, and then what is under the accounts' own ids
    stays too when newer messages do. keep: notes the files a step is about to drop, inside its transaction, and None once they are
    gone, so a stop in between never loses them. Returns {'messages', 'todos'}."""
    from machine.app import presses  # noqa: PLC0415
    before, workspace = before or '9999', workspace or WORKSPACE
    done = {'messages': 0, 'todos': 0}

    def told(count):
        done['messages'] += count
        progress(count)

    def with_files(work, todos=()):
        """One step whose rows have files: noted before it commits, dropped after it."""
        def noted(db):
            dropped, jobs, results = work(db)
            if jobs or results or any(dropped.values()):
                keep({'rows': {t: sorted(ids, key=str) for t, ids in dropped.items() if ids}, 'jobs': sorted(jobs), 'todos': list(todos), 'results': results})
            return dropped, jobs, results
        (dropped, jobs, results), _ = _step(store, stop, noted)
        work_removal._drop_files(config, dropped, jobs, presses=False)
        result_files.remove(workspace, results)
        presses.forget(_folder(config) / 'presses', store.sealer, set(todos))
        if jobs or results or any(dropped.values()):
            keep(None)

    def results_of(db, staying):
        """The results of to-dos that stay say what went: gone the same way. The to-dos are still there after a stop, so these are not named."""
        paths = result_files.todos_gone(db, staying) if staying else []
        if paths:
            keep({'results': paths})

        def drop():
            if paths:
                result_files.remove(workspace, paths)
                keep(None)
        return drop

    def cards():
        with store.connect() as db:
            going = sorted(todos(db, account_ids)[0])
        for start in range(0, len(going), CARDS):
            part = going[start:start + CARDS]
            with_files(lambda db, part=part: _cards(db, part, account_ids, before), part)
            done['todos'] += len(part)
    newer = False
    if before != '9999':
        with store.connect() as db:
            newer = any(db.execute('SELECT 1 FROM events WHERE account_id=? AND ingested_at>? LIMIT 1', (a, before)).fetchone() for a in account_ids)
    if not newer:
        cards()
    for account in account_ids:
        _messages(store, account_ids, account, before, stop, told, results_of)
    if not newer:
        cards()  # one a review was still making meanwhile
        with_files(lambda db: (_rest(db, config, account_ids), (), ()))
        kinds_held.fill(store.connect)  # the accounts with no message left go from it
    return done


def _holds(store_path, service):
    """Whether this folder is that service's chat store, and not something else a setting points at."""
    from machine.chat_stores import signal_store, telegram_store  # noqa: PLC0415
    expected = {'telegram': (telegram_store.DB_NAME,), 'signal': (signal_store.DB_NAME,), 'whatsapp': ('wacli.db', 'session.db')}.get(service, ())
    return store_path.is_dir() and not store_path.is_symlink() and any((store_path / name).is_file() for name in expected)


def forget_chats(config, stores):
    """The chats a mirror kept in its own store, one folder per connection: gone with its sync, unless another connection reads the
    same store or something of the owner's own keeps it. Telegram's and Signal's went when they were disconnected. Nothing
    is asked of the service: WhatsApp still lists the linked device until the owner removes it on their phone."""
    from machine.setup import whatsapp_setup  # noqa: PLC0415
    used = {os.path.realpath(Path(a['store']).expanduser()) for a in config.get('accounts') or [] if isinstance(a, dict) and a.get('store')}
    gone = 0
    for account in stores:
        path = Path(account['store']).expanduser()
        if os.path.realpath(path) in used or not _holds(path, account['service']):
            continue
        if account['service'] == 'whatsapp' and not whatsapp_setup.whatsapp_sync_remove(account):
            LOG.info('delete data: the WhatsApp store has a sync of its own and stays account=%s', account['id'])
            continue
        for folder in (path, *path.parent.glob(path.name + '.before-*')):  # and the copy an update of wacli keeps next to it
            shutil.rmtree(folder, ignore_errors=True)
        gone += 1
    return gone


# --- one item, from the worker -----------------------------------------------------------------------------------------

def connected(config, item):
    return bool({a.get('id') for a in config.get('accounts') or []} & set(item['accounts']))


def ready(config, saved, item):
    """'go' once the running service (config) let go of its accounts too, 'wait' until then, 'over' when one of them is in the
    settings (saved) again: whoever connected it since keeps what is there."""
    if item['state'] != 'waiting':
        return 'go'
    return 'over' if connected(saved, item) else 'wait' if connected(config, item) else 'go'


def run(store, config_path, config, item, stop=None, lock=None):
    """Everything of one item, from wherever the last run stopped. Returns delete's counts."""
    import onboarding  # noqa: PLC0415
    from machine.backup import core as nightly_backup  # noqa: PLC0415
    ids, lock = list(item['accounts']), lock or contextlib.nullcontext()
    if item['state'] == 'waiting':
        with store.connect() as db:
            total = sum(db.execute('SELECT count(*) FROM events WHERE account_id=?', (a,)).fetchone()[0] for a in ids)
        item = {**item, 'state': 'deleting', 'at': timeutil.stamp(), 'done': 0, 'total': total}
        change(config, item['id'], **{k: item[k] for k in ('state', 'at', 'done', 'total')})
    if not item.get('copied'):
        room(config)
        work_removal.backup_database(config, _folder(config) / work_removal.BACKUPS / item['copy'])
        change(config, item['id'], copied=True)
    nightly_backup.note_data_gone(config['database'], dict.fromkeys(ids, item['at']))
    if item.get('files'):
        _files_left(store, config, item['files'])
        change(config, item['id'], files=None)
    said = {'done': item.get('done', 0), 'at': time.monotonic()}

    def progress(count):
        said['done'] += count
        if time.monotonic() - said['at'] > 2:
            change(config, item['id'], done=said['done'])
            said['at'] = time.monotonic()
    again = connected(onboarding.load(config_path), item)  # connected under its old id by hand: what came in since stays
    done = delete(store, config, ids, before=item['at'] if again else None, stop=stop, progress=progress,
                  keep=lambda files: change(config, item['id'], files=files))
    forget_chats(config, item.get('stores') or ())
    with lock:
        taken(config_path, config, ids, keep=False)
    change(config, item['id'], state=None)
    LOG.info('delete data done accounts=%d messages=%d todos=%d', len(ids), done['messages'], done['todos'])
    return done
