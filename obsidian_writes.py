"""Writes to Obsidian notes after the owner's OK (docs/sources.md, Obsidian; doc_writes.py decides what is written and
shows it): a new note in the vault's "The Machine" folder, or an edit to a note of the to-do (its own obsidian.note
events, or a note made for it). Only with Can do things on the connection, which is off until the owner turns it on
(abilities.OPT_IN): the card calls it Allow edits in the help. A new note waits for the OK like an edit.

The desktop app writes the file (desktop/src/vault_write.rs). The Machine can't reach the app, so an approved write
waits as the action's uncertain state (doc_writes.unclear) until the app asks for it (ObsidianApp obsidian_writes) and
writes it, only where the note still is as approved: a new note only where no file is, an edit only while the file's
hash is the version the owner approved. The app then sends the note back like any change, and the manifest says how it
went (outcome): the hash of the approved text is the write; any other hash means the note was there or changed first,
and nothing was written (409).

An edit starts from the note's text as the Machine has it, and only when that text is the whole file (its hash is the
manifest's): a note cut to obsidian.TEXT_MAX, or one that isn't UTF-8, can't be edited here."""
import hashlib
import json
import re

from machine.sources import obsidian

FOLDER = 'The Machine'
NAME = re.compile(r'[\\/:*?"<>|#^\[\]\x00-\x1f]')
WAITING = 'Waiting for The Machine desktop app to save it in your vault. It is written once.'
PENDING_MAX = 10  # writes handed to the app in one answer
PENDING_CHARS = 200_000
_STORES = {}


def writes_on(config, account, helpers=None):
    """{'create', 'edit'} with Can do things on (opt-in), through the desktop app; else nothing."""
    import abilities  # noqa: PLC0415
    if account.get('shared') or not abilities.actions_on(account) or account.get('transport', obsidian.TRANSPORT) != obsidian.TRANSPORT:
        return set()
    return {'create', 'edit'}


def hash_of(text):
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def note_path(title):
    """A new note's path: its title as a file name in FOLDER, without the characters Obsidian links can't hold."""
    name = ' '.join(NAME.sub('-', str(title)).split()).strip(' .-')[:120] or 'Note'
    return f'{FOLDER}/{name}.md'


def markdown(text):
    """New text as Markdown: doc_writes' paragraphs and "# " headings, a blank line between them."""
    return '\n\n'.join(line for line in str(text).split('\n') if line.strip()) + '\n'


def apply(text, changes):
    """The note's new text: each approved change in order (doc_writes.resolve checked each against the note). Raises
    ValueError when one no longer fits."""
    for change in changes:
        if 'find' in change or 'after' in change:
            needle = change.get('find', change.get('after'))
            if text.count(needle) != 1:
                raise ValueError(needle)
            at = text.index(needle)
            if 'find' in change:
                text = text[:at] + change['replace'] + text[at + len(needle):]
                continue
            end = text.find('\n', at + len(needle))
            end = len(text) if end < 0 else end
            text = text[:end] + '\n\n' + markdown(change['insert']).rstrip('\n') + text[end:]
        else:
            text = text.rstrip('\n') + '\n\n' + markdown(change['append'])
    return text


def store_of(config):
    """The Machine's store for this config, opened once a process (as it is: protect None)."""
    path = str(config['database'])
    if path not in _STORES:
        from machine.main import Store  # noqa: PLC0415 - sealed columns stay sealed, as retention's
        _STORES[path] = Store(path)
    return _STORES[path]


def note(store, account_id, path):
    """(the note's text, the manifest's hash) as the Machine has them; text None when there is none."""
    key = obsidian.key_of(path)
    with store.connect() as db:
        row = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=? AND kind=? AND deleted=0',
                         (account_id, key, obsidian.KIND)).fetchone()
        have = db.execute('SELECT hash FROM obsidian_notes WHERE account_id=? AND key=?', (account_id, key)).fetchone()
    rows = store.events([account_id], event_ids=[row[0]], kinds=[obsidian.KIND]) if row else []
    return (rows[0]['body'] if rows else None), (have[0] if have else None)


class Writer:
    """doc_writes' writer for one Obsidian connection (connectors/docs.py hands it here)."""
    provider = 'obsidian'

    def __init__(self, config, account, helpers):
        if account.get('shared') or account.get('transport', obsidian.TRANSPORT) != obsidian.TRANSPORT:
            raise helpers.SourceError('docs_writes_unsupported')
        self.config, self.account, self.helpers = config, account, helpers

    def snapshot(self, path):
        """The note as doc_writes edits it: version (its hash), title, and its lines as paragraphs."""
        if obsidian.clean_path(path) != path:
            raise self.helpers.SourceError('docs_gone')
        text, version = note(store_of(self.config), self.account['id'], path)
        if text is None or version is None:
            raise self.helpers.SourceError('docs_gone')
        if hash_of(text) != version:
            raise self.helpers.SourceError('obsidian_note_not_whole')
        return {'version': version, 'title': path.rsplit('/', 1)[-1][:-3], 'paragraphs': [{'text': line} for line in text.split('\n')]}

    def proof(self, action):
        """Before the write: the vault (its connection), where it goes, the hash it will have and the one it replaces
        (None: a new note), which is the version approved."""
        vault = self.account.get('connection')
        if action['op'] == 'create':
            path = note_path(action['title'])
            return {'connection': vault, 'path': path, 'hash': hash_of(markdown(action['body'])), 'base': None}
        text, version = note(store_of(self.config), self.account['id'], action['file_id'])
        if text is None or version != action.get('version'):
            raise self.helpers.SourceError('docs_changed')
        try:
            new = apply(text, action['changes'])
        except ValueError:
            raise self.helpers.SourceError('docs_changed') from None
        return {'connection': vault, 'path': action['file_id'], 'hash': hash_of(new), 'base': version}

    def outcome(self, action):
        """What the manifest says of an approved write: written ({message_id}), refused (409: the note was there or
        changed first), or still waiting for the app ({})."""
        proof = action.get('proof') or {}
        if not proof.get('path') or not proof.get('hash'):
            return {}
        if proof.get('connection') != self.account.get('connection'):
            return {'rejected': 404}  # another vault picked since: never written there
        with store_of(self.config).connect() as db:
            have = db.execute('SELECT hash FROM obsidian_notes WHERE account_id=? AND key=?',
                              (self.account['id'], obsidian.key_of(proof['path']))).fetchone()
        have = have[0] if have else None
        if have == proof['hash']:
            return {'message_id': 'docwrite:' + proof['path']}
        return {} if have == proof.get('base') else {'rejected': 409}


def pending(store, config, account):
    """The approved writes of this connection still waiting for the desktop app, each as the app writes it: {id, path,
    base (None for a new note), hash, text}. An edit whose note changed since is left out: its outcome says so."""
    out, size = [], 0
    if not writes_on(config, account):  # Can do things turned off since: nothing is written
        return out
    with store.connect() as db:
        rows = db.execute("SELECT id,payload FROM action_jobs WHERE status IN ('sending','uncertain') ORDER BY created_at").fetchall()
    for job_id, payload in rows:
        try:
            action = json.loads(payload)
        except (TypeError, ValueError):
            continue
        proof = action.get('proof') or {}
        if (action.get('kind') != 'doc_write' or action.get('provider') != Writer.provider or action.get('account_id') != account['id']
                or not proof.get('path') or not proof.get('hash') or proof.get('connection') != account.get('connection')):
            continue
        if action['op'] == 'create':
            text = markdown(action['body'])
        else:
            current, version = note(store, account['id'], proof['path'])
            if current is None or version != proof.get('base') or hash_of(current) != version:
                continue
            try:
                text = apply(current, action['changes'])
            except ValueError:
                continue
        if hash_of(text) != proof['hash'] or size + len(text) > PENDING_CHARS:
            continue
        out.append({'id': job_id, 'path': proof['path'], 'base': proof.get('base'), 'hash': proof['hash'], 'text': text})
        size += len(text)
        if len(out) >= PENDING_MAX:
            break
    return out
