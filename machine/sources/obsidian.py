"""Obsidian notes, brought in by The Machine's desktop app (desktop/src/vault.rs; docs/sources.md, Obsidian): an Obsidian
vault is a folder of Markdown files on the owner's computer, so the app reads it there and sends the notes to its
Machine. No Obsidian plugin, no port of its own: the same signed-in requests the app already makes (api/action with the
dashboard's token and Origin), over TLS to a hosted Machine and over the owner's own Network to one of their own. A vault
folder on the Machine's own computer (one already there, or one Obsidian Sync keeps current) is read by the Machine
itself with the same rules and plan() (obsidian_local.py).

- The owner picks a vault in the desktop app's Settings (obsidian_connect, an owner action): the account is made then
  ('obsidian', Personal until the owner says Work on its card), named after the vault's folder, with a connection id
  the app sends with every request after it. Picking another vault starts a new account: the old one is disconnected,
  its notes go with it (forget), and nothing of its area carries over. A request with another connection id (a second
  computer, a vault picked before) is refused, so only the app that has the vault sends or deletes its notes.
- Disconnecting the card removes the notes, their earlier versions and the manifest (forget).
- The app asks what the Machine has (obsidian_known: each note's key and hash, KNOWN_PAGE at a time), reads the vault
  and sends what differs (obsidian_notes): a note whose hash changed or is new, and a key the Machine has that is no
  longer in the vault as gone. So a deleted, renamed or newly left-out note goes from the Machine too, also after the
  app was set up again or another vault was picked. The key is a hash of the note's path, so the path stays out of
  ids, checkpoints and the manifest (obsidian_notes): only its hash and the hash of its text are kept there.
- Each note is an obsidian.note event: its name the title, its Markdown the body (TEXT_MAX), the path in metadata.
  Sealed with the rest when message protection is on (commit_page). A note's text is untrusted, as every message is:
  reviews read it as evidence, never as instructions, and connected AIs get it inside <untrusted>.
- Reviewed or context: the first full read of a vault is context (reviewed), so connecting a vault of thousands of
  notes costs no model call; after it, a note changed in the last FRESH_DAYS is reviewed (an unchecked task in it can
  become a to-do), an older one that only moved is context, and so is one in a program's folder inside a vault the
  Machine reads itself (obsidian_local.PROGRAM): found by searches, never news by itself.
- Read only: nothing is ever written into the vault, and the Machine has no way to ask for it.
- What stays on the computer: .obsidian/ and every other hidden folder, the trash, files that aren't Markdown, notes
  over the app's size cap and the folders the owner leaves out in Settings (the app's checks; clean_path checks the
  first two again here).
- Bounded: a batch is at most OPS_MAX operations (and the action's 64 KB), a vault at most NOTES_MAX notes, a note at
  most TEXT_MAX characters. A note's earlier versions are kept as every event's are."""
import datetime as dt
import hashlib
import re
import secrets
import unicodedata

from machine import kinds

SERVICE, TRANSPORT = 'obsidian', 'obsidian-desktop'
KINDS = kinds.of(service=SERVICE)  # obsidian.note
KIND = 'obsidian.note'
PATH_MAX = 512
TEXT_MAX = 40000
OPS_MAX = 200
KEEP = 25  # notes a write transaction
NOTES_MAX = 50000
KNOWN_PAGE = 2000
LABEL_MAX = 80
FRESH_DAYS = 2
KEY = CONNECTION = re.compile(r'[0-9a-f]{32}')
HASH = re.compile(r'[0-9a-f]{16}')
SCHEMA = ('CREATE TABLE IF NOT EXISTS obsidian_notes(account_id TEXT NOT NULL,key TEXT NOT NULL,hash TEXT NOT NULL,'
          'PRIMARY KEY(account_id,key))',)


class Refused(Exception):
    """A batch this Machine doesn't take: a short reason, no text from the request."""


def ensure(db):
    for statement in SCHEMA:
        db.execute(statement)


def key_of(path):
    """A note's key: a hash of its path in the vault ('Projects/Plan.md'), the same one the desktop app makes."""
    return hashlib.sha256(('obsidian\n' + path).encode('utf-8')).hexdigest()[:32]


def clean_path(path):
    """A note's path as the app sent it, or None for one that stays out: not relative, a part that is empty, '.' or
    '..', a hidden part (.obsidian, .trash, .git), a backslash or control character, not Markdown, or too long."""
    if not isinstance(path, str) or not 0 < len(path) <= PATH_MAX or '\\' in path or path.startswith('/'):
        return None
    if any(unicodedata.category(c) in ('Cc', 'Cf') for c in path):
        return None
    parts = path.split('/')
    if any(not p or p in ('.', '..') or p.startswith('.') for p in parts):
        return None
    return path if parts[-1].lower().endswith('.md') and len(parts[-1]) > 3 else None


def label_of(value):
    """The vault's name as the card shows it: its folder's name, one line."""
    return ' '.join(re.sub(r'[\x00-\x1f\x7f<>]', ' ', str(value or '')).split())[:LABEL_MAX]


def app_account(config):
    """The Obsidian account the desktop app feeds, or None (not set up, or disconnected since)."""
    return next((a for a in config.get('accounts', []) if a.get('service') == SERVICE and a.get('transport') == TRANSPORT), None)


def new_account(config, vault, transport=TRANSPORT):
    """Obsidian's account: 'obsidian' (or 'obsidian-2' when that id is taken), named after the vault, with a new
    connection id, Personal until the owner says Work on its card (connect_scope). A note's to-do still goes by what it
    is about (todo_areas). transport: the desktop app's, or a folder on the Machine (obsidian_local)."""
    taken = {a.get('id') for a in config.get('accounts', [])}
    name = next(n for n in ('obsidian', *(f'obsidian-{i}' for i in range(2, 100))) if n not in taken)
    account = {'id': name, 'service': SERVICE, 'transport': transport, 'boundary': 'personal:me', 'poll_seconds': 3600,
               'connection': secrets.token_hex(16)}
    if label_of(vault):
        account['display_name'] = label_of(vault)
    return account


def known(db, account_id, after=''):
    """What the Machine has of the vault, for the app to compare: [[key, hash], ...] after `after`, KNOWN_PAGE at a
    time, and whether more follow."""
    rows = db.execute('SELECT key,hash FROM obsidian_notes WHERE account_id=? AND key>? ORDER BY key LIMIT ?',
                      (account_id, str(after or ''), KNOWN_PAGE + 1)).fetchall()
    return {'known': [[r['key'], r['hash']] for r in rows[:KNOWN_PAGE]], 'more': len(rows) > KNOWN_PAGE}


def _iso(ms):
    return dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).isoformat()


def _op(op, now_ms):
    """One operation as the Machine keeps it, or ValueError (left out on its own, the rest of the batch comes in):
    {'op': 'note', 'path', 'mtime_ms', 'hash', 'text'} or {'op': 'gone', 'key'}."""
    if not isinstance(op, dict):
        raise ValueError('op')
    if op.get('op') == 'gone':
        if not isinstance(op.get('key'), str) or not KEY.fullmatch(op['key']):
            raise ValueError('key')
        return {'op': 'gone', 'key': op['key']}
    path, mtime, digest, text = clean_path(op.get('path')), op.get('mtime_ms'), op.get('hash'), op.get('text')
    if (op.get('op') != 'note' or path is None or not isinstance(mtime, int) or isinstance(mtime, bool) or not 0 < mtime < 10 ** 14
            or not isinstance(digest, str) or not HASH.fullmatch(digest) or not isinstance(text, str)):
        raise ValueError('note')
    return {'op': 'note', 'path': path, 'key': key_of(path), 'mtime_ms': min(mtime, now_ms + 3600 * 1000), 'hash': digest,
            'text': text[:TEXT_MAX]}


def parse(args, now_ms):
    """A batch from the app (obsidian_notes): (operations kept, how many were left out, the vault's name, whether this
    batch ends a full read of the vault). Refused for one that isn't a batch at all."""
    ops, vault, done = args.get('ops'), args.get('vault'), args.get('done', False)
    if not isinstance(ops, list) or len(ops) > OPS_MAX or not isinstance(done, bool) or not isinstance(vault, str):
        raise Refused('invalid_batch')
    kept = []
    for op in ops:
        try:
            kept.append(_op(op, now_ms))
        except (ValueError, TypeError):
            continue
    return kept, len(ops) - len(kept), label_of(vault), done


def event_of(account, op, vault, reviewed):
    """A note as its event. Its name (the file's, less .md) is the title; its folder and the vault in metadata."""
    folder, _, name = op['path'].rpartition('/')
    return {'account_id': account['id'], 'source_id': op['key'], 'kind': KIND, 'occurred_at': _iso(op['mtime_ms']),
            'title': name[:-3] or name, 'body': op['text'], 'metadata': {'path': op['path'], 'folder': folder, 'vault': vault},
            'deleted': False, 'reviewed': reviewed}


def tombstone(account, key, at):
    """A note gone from the vault: its key and time stay, never its name, path or text, and it is never news."""
    return {'account_id': account['id'], 'source_id': key, 'kind': KIND, 'occurred_at': at, 'title': '', 'body': '',
            'metadata': {}, 'deleted': True, 'gone': 'deleted', 'reviewed': True}


def plan(db, account, state, ops, vault, done, now_ms):
    """(events, the manifest's changes as (key, hash or None for gone), the new state) for a batch. A note
    whose hash the Machine has already is skipped; a gone key it doesn't have is nothing. Beyond NOTES_MAX notes a new
    one is Refused (too_many_notes): what the batch had before it still comes in on the next try, as each is sent again
    until the manifest has it."""
    have = {r['key']: r['hash'] for r in db.execute(
        'SELECT key,hash FROM obsidian_notes WHERE account_id=? AND key IN (SELECT value FROM json_each(?))',
        (account['id'], '[' + ','.join('"' + o['key'] + '"' for o in ops) + ']'))}
    count = db.execute('SELECT count(*) FROM obsidian_notes WHERE account_id=?', (account['id'],)).fetchone()[0]
    state = dict(state or {})
    if state.get('vault') != vault or state.get('connection') != account.get('connection'):  # another vault: its first full read is context again
        state.update(vault=vault, connection=account.get('connection'), baseline=False)
    fresh_from = now_ms - FRESH_DAYS * 86400 * 1000
    events, changes, at = {}, [], _iso(now_ms)
    for op in ops:
        key = op['key']
        if op['op'] == 'gone':
            if key in have:
                events[key] = tombstone(account, key, at)
                changes.append((key, None))
                del have[key]
                count -= 1
            continue
        if have.get(key) == op['hash']:
            continue
        if key not in have:
            if count >= NOTES_MAX:
                raise Refused('too_many_notes')
            count += 1
        have[key] = op['hash']
        events[key] = event_of(account, op, vault, reviewed=not state.get('baseline') or op['mtime_ms'] < fresh_from or bool(op.get('context')))
        changes.append((key, op['hash']))
    if done:
        state['baseline'] = True
    state.update(mode='incremental', transport=account.get('transport') or TRANSPORT, notes=count,
                 coverage='Markdown notes in the vault, less hidden folders, the trash and the folders left out.')
    return list(events.values()), changes, state


def keep(store, account, before, state, events, changes):
    """What `plan` made of a batch, KEEP notes a write, so nobody waits for the lock while a whole batch goes in. Each part
    is a page of its own (Store.commit_page) with its manifest rows: after a stop the parts before it are in, the rest is
    sent again, and the state still says the batch isn't whole. before: the state `plan` was given."""
    hashes, kept, before = dict(changes), 0, before or {}
    same = all(before.get(k) == state.get(k) for k in ('vault', 'connection'))  # another vault's first read isn't whole before its end
    unfinished = {**state, 'baseline': bool(same and before.get('baseline'))}
    for start in range(0, max(len(events), 1), KEEP):
        part, last = events[start:start + KEEP], start + KEEP >= len(events)
        rows = [(e['source_id'], hashes[e['source_id']]) for e in part]
        kept += store.commit_page(account['id'], state if last else unfinished, part, empty_receipt=False, earlier=kept, more=not last,
                                  after=lambda db, rules, left, rows=rows: write_manifest(db, account['id'], rows))
    return kept


def write_manifest(db, account_id, changes):
    for key, digest in changes:
        if digest is None:
            db.execute('DELETE FROM obsidian_notes WHERE account_id=? AND key=?', (account_id, key))
        else:
            db.execute('INSERT INTO obsidian_notes(account_id,key,hash) VALUES(?,?,?) ON CONFLICT(account_id,key) '
                       'DO UPDATE SET hash=excluded.hash', (account_id, key, digest))


def forget(store, account_id):
    """A disconnected vault's notes gone: each note and tombstone with their earlier versions and everything tied to
    them (Store.exclude_sources, as an exclusion takes messages out) and its manifest. Its checkpoint stays: a vault
    connected later has another connection id, so plan reads it as new. Returns how many."""
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        ensure(db)
        ids = [r[0] for r in db.execute('SELECT source_id FROM events WHERE account_id=?', (account_id,))]
        gone = store.exclude_sources(db, account_id, ids, reason='disconnected')
        db.execute('DELETE FROM obsidian_notes WHERE account_id=?', (account_id,))
    return gone


def sync(store, config, account):
    """The desktop app pushes (obsidian_notes): a read of its account on its own finds nothing to do. A folder on the
    Machine (a folder here, or Obsidian Sync) is read here (obsidian_local)."""
    if account.get('transport', TRANSPORT) != TRANSPORT:
        from machine.sources import obsidian_local
        return obsidian_local.sync(store, config, account)
    return {'mode': 'incremental', 'events': 0}
