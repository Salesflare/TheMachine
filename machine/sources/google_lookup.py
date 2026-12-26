"""Looking something up in the owner's own Google while a to-do's run works: files in Drive (one read whole: a Doc, Sheet, Slides, PDF, Word
or text file) and contacts, with the gog sign-in the app already reads mail with. The app asks Google itself: a run never gets the
keyring's password. Only reading, only with a scope that sign-in holds, and nothing found is stored."""
import json
import re
import subprocess
import tempfile
from pathlib import Path

from machine import abilities, google_links, kept_answer
from machine.sources import google_files
from machine.sources.live_lookup import Refused, ROWS, said
from machine.sources.reading import credential, gog_call, gog_env, SourceError

SERVICE, BASE = 'google', 'https://www.googleapis.com/auth/'
LOOKS = {'files': 'in Drive, by words', 'file': 'one read, by id; query is a part of a sheet, like Tab!A1:H200, or slides, like 21-40', 'comments': 'on a file, by its id',
         'contacts': 'by name or email'}
DRIVE = (BASE + 'drive.readonly', BASE + 'drive')
READ_AS = 'names,emailAddresses,phoneNumbers,organizations'
PEOPLE = (  # where people are, the scopes that read it, and how it is asked
    ('contacts', (BASE + 'contacts.readonly', BASE + 'contacts'), 'people.people.searchContacts', {'readMask': READ_AS}),
    ('directory', (BASE + 'directory.readonly',), 'people.people.searchDirectoryPeople', {'readMask': READ_AS, 'sources': 'DIRECTORY_SOURCE_TYPE_DOMAIN_PROFILE'}),
    ('others written with', (BASE + 'contacts.other.readonly',), 'people.otherContacts.search', {'readMask': 'names,emailAddresses,phoneNumbers'}),
)
PART, MOST_BYTES = 14_000, 10_000_000  # characters of one answer; bytes of a file that is fetched to read
WORD = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
GOOGLE = {'application/vnd.google-apps.spreadsheet': google_links.SHEETS, 'application/vnd.google-apps.presentation': google_links.SLIDES}
DOC = 'application/vnd.google-apps.document'
_scopes = kept_answer.Kept('google scopes', 600, 24 * 3600)


def _docs():
    from machine.sources.connectors import load_connector  # it imports the connections' own modules
    return load_connector('docs')


def granted(config, account):
    """What this sign-in may do, by gog's own list. Unknown is nothing."""
    import next_actions

    def ask():
        try:
            return frozenset(next_actions.granted_scopes(config, credential, account))
        except Exception:  # noqa: BLE001 - no program, no keyring, an answer it can't read
            return frozenset()
    return _scopes.get((config.get('gog'), account['email'], account.get('client')), ask)


def ask_again(config, account):
    """Forget what this sign-in was last known to cover: the next granted() asks gog."""
    _scopes.found.pop((config.get('gog'), account['email'], account.get('client')), None)


def first(scopes, have):
    return next((s for s in scopes if s in have), None)


def accounts(config):
    """The owner's own Google sign-ins through gog that read files or contacts, neither ability switched off."""
    found = [a for a in (config or {}).get('accounts') or [] if isinstance(a, dict) and a.get('service', 'gmail') == 'gmail' and a.get('transport') == 'gog']
    if not found or not config.get('gog'):
        return []
    reads = {s for _, scopes, _, _ in PEOPLE for s in scopes} | set(DRIVE)
    return [a for a in found if _docs().gog_google(a) and a.get('client') and a.get('enabled') is not False and abilities.signals_on(a) and a.get('actions') is not False
            and reads & granted(config, a)]


def look(config, there, what, query='', id='', offset=0):
    """there: the sign-ins in the to-do's own area (DocsApp.google_look)."""
    query, id = ' '.join(str(query or '').split())[:200], str(id or '').strip()
    if what not in LOOKS:
        raise Refused(f'look is one of {", ".join(LOOKS)} for google.')
    if not there:
        raise Refused('No Google sign-in in this to-do’s area reads files or contacts. Carry on with what you have.')
    if what in ('file', 'comments'):
        id = next((found for _, found, _ in google_links.find(id)), id)
        if not re.fullmatch(google_links.ID, id):
            raise Refused('Give the id of the file, from look files or from its link.')
    elif not query:
        raise Refused('Give query.')
    offset = offset if isinstance(offset, int) and not isinstance(offset, bool) and offset > 0 else 0
    found, errors = [], []
    for account in there:
        try:
            if what == 'file':
                return _file(config, account, id, query, offset)
            if what == 'comments':
                return _comments(config, account, id)
            found += (_files if what == 'files' else _people)(config, account, query)
        except (SourceError, KeyError, OSError) as error:
            errors.append(error)
    if errors and not found:
        raise Refused(told(errors[0]))
    return {'found': found, **({'note': 'Not every Google sign-in answered.'} if errors else {})}


def told(error):
    category = getattr(error, 'category', '')
    if category == 'no_scope':
        return 'No Google sign-in in this to-do’s area may read that. Carry on with what you have; it is nothing the owner has to sign in for.'
    if category == 'docs_range_unknown':
        return 'That part is not in the file. Read it without query first: it lists the tabs.'
    return said('Google', error)


def _need(scopes, config, account):
    scope = first(scopes, granted(config, account))
    if not scope:
        raise SourceError('no_scope')
    return scope


def _files(config, account, query):
    words = query.replace('\\', '\\\\').replace("'", "\\'")
    found = gog_call(config, account, 'drive', 'v3', 'drive.files.list', {
        'q': f"trashed = false and (name contains '{words}' or fullText contains '{words}')", 'pageSize': ROWS, 'spaces': 'drive', 'corpora': 'allDrives',
        'includeItemsFromAllDrives': True, 'supportsAllDrives': True, 'fields': 'files(id,name,mimeType,webViewLink,modifiedTime,owners(displayName))'},
        _need(DRIVE, config, account))
    return [{'id': f['id'], 'name': str(f.get('name') or '')[:300], 'type': _type(f), 'changed': f.get('modifiedTime'), 'url': f.get('webViewLink'),
             'owner': next((o.get('displayName') for o in f.get('owners') or [] if isinstance(o, dict)), None), 'account': account['id']}
            for f in found.get('files') or [] if isinstance(f, dict) and f.get('id')]


def _type(file):
    return str(file.get('mimeType') or '').removeprefix('application/vnd.google-apps.')[:80]


def _file(config, account, id, part, offset):
    scope = _need(DRIVE, config, account)
    about = gog_call(config, account, 'drive', 'v3', 'drive.files.get', {'fileId': id, 'supportsAllDrives': True, 'fields': 'id,name,mimeType,webViewLink,modifiedTime,size'}, scope)
    kind, out = about.get('mimeType'), {'name': about.get('name'), 'type': _type(about), 'changed': about.get('modifiedTime'), 'url': about.get('webViewLink')}
    if kind in GOOGLE:
        from machine.sources.connectors import CONNECTOR_HELPERS
        read = google_files.Reader(_docs().GogGoogle(config, account, CONNECTOR_HELPERS), GOOGLE[kind],
                                   _need(google_files.READS[GOOGLE[kind]], config, account)).read(id, (), part)
        text = read['text']
        out |= {'note': 'Not all of it was read. Ask for another part with query.'} if read.get('truncated') else {}
    else:
        text = _fetched(config, account, about)
    if not text:
        return {**out, 'note': 'It has no text to read here. Give the owner its link.'}
    piece = text[offset:offset + PART]
    while len(json.dumps(piece, ensure_ascii=False)) > PART + 500:  # as it is sent, quotes and line ends count double: nothing may fall off the end
        piece = piece[:len(piece) * 9 // 10]
    return {**out, 'text': piece, **({'more': f'Ask again with offset {offset + len(piece)}.'} if len(text) > offset + len(piece) else {})}


def _comments(config, account, id):
    """The open comments on a file, with their ids: a reply is a next action (machine/sending/drive_writes.py)."""
    found = gog_call(config, account, 'drive', 'v3', 'drive.comments.list', {'fileId': id, 'pageSize': 100, 'fields':
                     'comments(id,content,resolved,createdTime,quotedFileContent(value),author(displayName),replies(content,createdTime,author(displayName)))'}, _need(DRIVE, config, account))
    return {'found': [{'id': c['id'], 'by': (c.get('author') or {}).get('displayName'), 'at': c.get('createdTime'), 'text': str(c.get('content') or '')[:1500],
                       **({'on': str(c['quotedFileContent'].get('value') or '')[:300]} if isinstance(c.get('quotedFileContent'), dict) else {}),
                       'replies': [{'by': (r.get('author') or {}).get('displayName'), 'text': str(r.get('content') or '')[:800]} for r in c.get('replies') or [] if r.get('content')][-10:]}
                      for c in found.get('comments') or [] if isinstance(c, dict) and c.get('id') and not c.get('resolved')]}


def _fetched(config, account, about):
    """The text of a Google Doc, or of a PDF, Word or text file. Fetched to a folder that goes away with the answer."""
    kind = str(about.get('mimeType') or '')
    if not (kind in (DOC, WORD, 'application/pdf', 'application/json') or kind.startswith('text/')) or int(about.get('size') or 0) > MOST_BYTES:
        return ''
    with tempfile.TemporaryDirectory(prefix='drive-') as folder:
        try:
            done = subprocess.run([config['gog'], 'drive', 'download', about['id'], '--out', str(Path(folder) / 'file.txt'), *(['--format', 'txt'] if kind == DOC else []),
                                   '--account', account['email'], '--client', account['client'],
                                   '--readonly', '--json', '--no-input'], env=gog_env(config), capture_output=True, text=True, timeout=90)
        except subprocess.TimeoutExpired:
            raise SourceError('timeout') from None
        out = next((f for f in Path(folder).iterdir() if f.is_file()), None)  # a Doc's gets the ending gog gives it
        if done.returncode or not out or out.stat().st_size > MOST_BYTES:
            status = re.search(r'\b(4\d\d|5\d\d)\b', done.stderr or '')
            raise SourceError('drive', int(status[1]) if status else None)
        data = out.read_bytes()
    if kind == WORD:
        return _docs().word_text(data)
    if kind == 'application/pdf':
        from machine import file_text
        return file_text.apart(data, 200_000)
    return data.decode('utf-8-sig', 'replace')


def _people(config, account, query):
    have, found, asked, last = granted(config, account), {}, 0, None
    for where, scopes, method, params in PEOPLE:
        scope = first(scopes, have)
        if not scope:
            continue
        try:
            rows = _persons(gog_call(config, account, 'people', 'v1', method, {**params, 'query': query, 'pageSize': ROWS}, scope))
            if not rows and 'search' in method and 'Directory' not in method:  # Google fills this search's index on the first question
                rows = _persons(gog_call(config, account, 'people', 'v1', method, {**params, 'query': query, 'pageSize': ROWS}, scope))
            asked += 1
        except SourceError as error:  # a sign-in without a directory, say: the other places still answer
            last = error
            continue
        for person in rows:
            found.setdefault(json.dumps([person.get('name'), person.get('emails')]), {**person, 'from': where, 'account': account['id']})
    if not asked:
        raise last or SourceError('no_scope')
    return list(found.values())[:ROWS]


def _persons(data):
    rows = data.get('people') or [r.get('person') for r in data.get('results') or [] if isinstance(r, dict)]
    return [p for p in map(_person, rows) if p]


def _person(raw):
    if not isinstance(raw, dict):
        return None

    def values(key, name):
        return list(dict.fromkeys(str(v[name])[:200] for v in raw.get(key) or [] if isinstance(v, dict) and v.get(name)))[:5]
    work = next((o for o in raw.get('organizations') or [] if isinstance(o, dict)), {})
    return {k: v for k, v in {'name': next(iter(values('names', 'displayName')), None), 'emails': values('emailAddresses', 'value'),
                              'phones': values('phoneNumbers', 'value'), 'company': work.get('name'), 'title': work.get('title')}.items() if v}
